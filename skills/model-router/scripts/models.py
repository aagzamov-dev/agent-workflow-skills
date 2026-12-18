#!/usr/bin/env python3
"""Resolve available stable Codex model families and cache the IDs locally."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import time


MODEL_ID = re.compile(r'gpt-([0-9]+)(?:\.([0-9]+))?-(sol|astra|terra)')
CACHE_TTL = 24 * 60 * 60


def select_models(model_ids):
    latest = {}
    for model_id in model_ids:
        if not isinstance(model_id, str):
            continue
        match = MODEL_ID.fullmatch(model_id)
        if not match:
            continue
        major, minor, family = match.groups()
        version = (int(major), int(minor or 0), model_id)
        if family not in latest or version > latest[family]:
            latest[family] = version
    return {family: version[2] for family, version in latest.items()}


def cache_path(scope):
    digest = hashlib.sha256(scope.encode('utf-8')).hexdigest()
    return Path.home() / '.agent-workflow-skills/cache' / f'codex-{digest}.json'


def read_cache(path):
    try:
        entry = json.loads(path.read_text(encoding='utf-8'))
        created = entry['created_at']
        models = entry['models']
        if type(created) not in (int, float) or not 0 <= time.time() - created < CACHE_TTL:
            return None
        if not isinstance(models, dict) or not models or select_models(models.values()) != models:
            return None
        return models
    except (OSError, ValueError, KeyError, TypeError, OverflowError):
        return None


def write_cache(path, models):
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    descriptor, temporary = tempfile.mkstemp(prefix='.models-', dir=path.parent)
    try:
        with os.fdopen(descriptor, 'w', encoding='utf-8') as stream:
            json.dump({'created_at': time.time(), 'models': models}, stream)
        os.replace(temporary, path)
    finally:
        Path(temporary).unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scope', required=True, help='Nonsecret Codex client/account identifier')
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument('--models', nargs='*', help='Available Codex model IDs')
    actions.add_argument('--invalidate', action='store_true', help='Remove the cached selection')
    args = parser.parse_args()
    if not args.scope.strip():
        parser.error('--scope must not be empty')

    path = cache_path(args.scope)
    try:
        if args.invalidate:
            path.unlink(missing_ok=True)
            return 0
        if args.models is None:
            models = read_cache(path)
        else:
            models = select_models(args.models)
            if models:
                write_cache(path, models)
            else:
                path.unlink(missing_ok=True)
    except (OSError, ValueError):
        print('Unable to update the Codex model cache.', file=sys.stderr)
        return 1

    if not models:
        return 1
    print(json.dumps(models, sort_keys=True))
    return 0


if __name__ == '__main__':
    sys.exit(main())
