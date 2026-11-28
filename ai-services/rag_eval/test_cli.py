import os
import subprocess
import sys
from pathlib import Path

import pytest

from rag_eval import __main__ as cli


@pytest.mark.parametrize('argv', [
    ['run', '--btc-root', '/missing', '--out', '/not-created'],
    ['judge', '--run', '/missing', '--out', '/not-created'],
])
def test_live_requires_explicit_opt_in_before_config_or_paths(argv, monkeypatch):
    monkeypatch.setenv('LLM_API_KEY', '')
    with pytest.raises(SystemExit) as exc:
        cli.main(argv)
    assert exc.value.code == 2


def test_help_and_replay_do_not_require_credentials(tmp_path):
    env = {'PATH': os.environ['PATH'], 'PYTHONPATH': str(Path(__file__).resolve().parents[1]),
           'HOME': str(tmp_path)}
    help_result = subprocess.run([sys.executable, '-m', 'rag_eval', '--help'],
                                 env=env, text=True, capture_output=True)
    assert help_result.returncode == 0
    assert 'retrieval' in help_result.stdout
    replay = subprocess.run([sys.executable, '-m', 'rag_eval', 'score',
        '--run', str(tmp_path / 'missing'), '--out', str(tmp_path / 'scores')],
        env=env, text=True, capture_output=True)
    assert replay.returncode == 2
    assert 'LLM_API_KEY' not in replay.stderr


def test_cli_offline_score_and_compare(tmp_path):
    import asyncio
    from rag_eval.runner import collect
    from rag_eval.test_dataset import BTC
    from rag_eval.test_runner import Retriever
    run = tmp_path / 'run'
    asyncio.run(collect(BTC, run, Retriever()))
    assert cli.main(['score', '--run', str(run), '--out', str(tmp_path / 'scores')]) == 0
    assert cli.main(['compare', '--before', str(tmp_path / 'scores'), '--after',
                     str(tmp_path / 'scores'), '--out', str(tmp_path / 'comparison')]) == 0
    assert (tmp_path / 'comparison/comparison.json').is_file()


def test_retrieval_configuration_does_not_require_generator_credentials(monkeypatch):
    from rag_eval import adapters
    monkeypatch.delenv('LLM_API_KEY', raising=False)
    settings = adapters.RetrievalSettings(_env_file=None,
        mcp_knowledge_url='http://localhost:8014/mcp', mcp_internal_token='offline')
    assert settings.mcp_knowledge_url.endswith('/mcp')


def test_retrieval_uses_submission_token_and_port(tmp_path, monkeypatch):
    from rag_eval import adapters

    env_file = tmp_path / '.env'
    env_file.write_text('MCP_INTERNAL_TOKEN=offline-token\nSUBMISSION_MCP_KNOWLEDGE_PORT=19014\n'
                        'KNOWLEDGE_POLICY_CONFIG_FILE=/missing/policy.json\n')
    for key in ('MCP_INTERNAL_TOKEN', 'MCP_KNOWLEDGE_URL', 'SUBMISSION_MCP_KNOWLEDGE_PORT',
                'KNOWLEDGE_POLICY_CONFIG_FILE'):
        monkeypatch.delenv(key, raising=False)
    monkeypatch.setattr(adapters, 'SUBMISSION_ENV', env_file, raising=False)
    settings = adapters.RetrievalSettings(_env_file=None)
    assert settings.mcp_knowledge_url == 'http://127.0.0.1:19014/mcp'
    assert settings.mcp_internal_token.get_secret_value() == 'offline-token'
    assert settings.knowledge_policy_config_file is None


def test_judge_uses_generator_connection_by_default(monkeypatch):
    from pydantic import ValidationError

    from app import configs
    from rag_eval.judging import JudgeSettings

    for key in ('RAG_EVAL_JUDGE_MODEL', 'RAG_EVAL_JUDGE_API_KEY', 'RAG_EVAL_JUDGE_BASE_URL'):
        monkeypatch.delenv(key, raising=False)
    generator = configs.Settings(_env_file=None, llm_model='test-model',
                                 llm_api_key='offline-key', llm_base_url='https://generator.example/v1')
    monkeypatch.setattr(configs, 'get_settings', lambda: generator)
    judge = JudgeSettings(_env_file=None)
    assert judge.model == 'test-model'
    assert judge.api_key.get_secret_value() == 'offline-key'
    assert judge.base_url == 'https://generator.example/v1'

    dedicated = JudgeSettings(_env_file=None, model='other-model', api_key='other-key')
    assert dedicated.base_url == 'https://api.openai.com/v1'
    assert dedicated.api_key.get_secret_value() == 'other-key'

    monkeypatch.setenv('RAG_EVAL_JUDGE_BASE_URL', 'https://other.example/v1')
    with pytest.raises(ValidationError):
        JudgeSettings(_env_file=None)
