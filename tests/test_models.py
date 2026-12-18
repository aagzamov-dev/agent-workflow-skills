"""Isolated checks for the Codex model inventory cache."""

import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import time
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / 'skills/model-router/scripts/models.py'


class ModelCacheTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix='model-cache-test-')
        self.addCleanup(self.temporary.cleanup)
        self.home = Path(self.temporary.name)
        self.cache = self.home / '.agent-workflow-skills/cache'
        self.scope = 'codex-desktop/account-1'

    def command(self, *args, scope=None, code=0):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), '--scope', scope or self.scope, *args],
            env={**os.environ, 'HOME': str(self.home), 'USERPROFILE': str(self.home)},
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result

    def cache_file(self):
        path, = self.cache.iterdir()
        return path

    def test_selects_latest_stable_model_per_family_and_reuses_cache(self):
        expected = {'sol': 'gpt-6.10-sol', 'astra': 'gpt-7-astra', 'terra': 'gpt-6.1-terra'}
        self.command(code=1)
        result = self.command(
            '--models', 'gpt-6.9-sol', 'gpt-6.10-sol', 'gpt-5.12-sol', 'gpt-7-astra',
            'gpt-6.2-astra', 'gpt-6.1-terra', 'gpt-9-sol-preview', 'gpt-9.1-astra-beta',
            'gpt-9.1.2-terra', 'claude-opus', 'gpt-8', 'gpt-8.2-sol-2026-12-01',
        )
        self.assertEqual(json.loads(result.stdout), expected)
        self.assertEqual(json.loads(self.command().stdout), expected)
        self.assertNotIn(self.scope, self.cache_file().name)
        self.assertNotIn(self.scope, self.cache_file().read_text())
        if os.name != 'nt':
            self.assertEqual(stat.S_IMODE(self.cache_file().stat().st_mode), 0o600)
            self.assertEqual(stat.S_IMODE(self.cache.stat().st_mode), 0o700)

    def test_scope_isolation_and_invalidate(self):
        self.command('--models', 'gpt-6.1-sol')
        for other in ('codex-cli/account-1', 'codex-desktop/account-2'):
            self.command(scope=other, code=1)
            self.command('--models', 'gpt-7-sol', scope=other)
        self.command('--invalidate')
        self.command('--invalidate')
        self.command(code=1)
        self.assertEqual(json.loads(self.command(scope='codex-cli/account-1').stdout),
                         {'sol': 'gpt-7-sol'})

    def test_refresh_replaces_absent_families_and_empty_refresh_invalidates(self):
        self.command('--models', 'gpt-6.1-sol', 'gpt-6.1-terra')
        result = self.command('--models', 'gpt-7-sol')
        self.assertEqual(json.loads(result.stdout), {'sol': 'gpt-7-sol'})
        self.assertEqual(json.loads(self.command().stdout), {'sol': 'gpt-7-sol'})
        self.command('--models', 'gpt-8-preview', code=1)
        self.command(code=1)
        self.command('--models', 'gpt-7-sol')
        self.command('--models', code=1)
        self.command(code=1)

    def test_expired_and_future_entries_are_misses(self):
        self.command('--models', 'gpt-6.1-sol')
        path = self.cache_file()
        entry = json.loads(path.read_text())
        for timestamp in (time.time() - 86400, time.time() + 3600, float('nan'), True, 'recent'):
            with self.subTest(timestamp=timestamp):
                path.write_text(json.dumps({**entry, 'created_at': timestamp}))
                self.command(code=1)
        self.command('--models', 'gpt-7-sol')
        self.assertEqual(json.loads(self.command().stdout), {'sol': 'gpt-7-sol'})

    def test_malformed_or_mislabeled_cache_is_a_miss(self):
        self.command('--models', 'gpt-6.1-sol')
        path = self.cache_file()
        for content in ('bad JSON', 'null', '[]', '{}', *(
            json.dumps({'created_at': time.time(), 'models': models})
            for models in ({}, [], {'sol': 'gpt-6.1-terra'}, {'other': 'gpt-6.1-sol'},
                           {'sol': 'gpt-7-sol-preview'}, {'sol': None})
        )):
            with self.subTest(content=content):
                path.write_text(content)
                self.command(code=1)


if __name__ == '__main__':
    unittest.main()
