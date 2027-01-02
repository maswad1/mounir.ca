#!/usr/bin/env python3
"""Owner-run secure setup: rclone OAuth -> protected GitHub secret through stdin.

Run on a trusted personal computer, never in Actions. Does not print or write
credentials or folder IDs. Requires a repository-specific drive.file rclone remote, custom
OAuth client, and an already configured restricted GitHub environment.
"""
import argparse
import datetime as dt
import getpass
import tempfile
import json
import re
from pathlib import Path
import subprocess
import sys

REPOSITORY = 'maswad1/mounir.ca'


def command(args, data=None):
    result = subprocess.run(args, input=data, capture_output=True, text=True)
    if result.returncode:
        raise ValueError('Secure setup command failed; check local rclone/gh authorization and permissions.')
    return result.stdout


def load_credential(remote, client_file, purpose='backup'):
    config = json.loads(command(['rclone', 'config', 'dump']))[remote]
    if config.get('type') != 'drive' or config.get('scope') != 'drive.file':
        raise ValueError('Expected the documented repository-specific drive.file Drive remote and drive.file scope.')
    client = json.loads(Path(client_file).read_text())['installed']
    if not client.get('client_secret') or client.get('client_id') != config.get('client_id'):
        raise ValueError('OAuth desktop client does not match the dedicated rclone remote.')
    token = json.loads(config['token'])
    if not token.get('refresh_token'):
        raise ValueError('A durable refresh token is required.')
    if not client.get('project_id'):
        raise ValueError('A separate repository OAuth project is required.')
    return {'type': 'authorized_user', 'repository': REPOSITORY, 'purpose': purpose,
            'scopes': ['https://www.googleapis.com/auth/drive.file'], 'project_id': client['project_id'],
            'client_id': config['client_id'],
            'client_secret': client['client_secret'], 'refresh_token': token['refresh_token']}


def configure(remote, folder, client_file):
    if not re.fullmatch(r'[A-Za-z0-9_-]+', folder):
        raise ValueError('Enter only the destination folder ID.')
    credential = load_credential(remote, client_file)
    import backup
    # Readiness validation only: no test uploads, mutation or retention with a
    # production token. Provider scope check happens before any Drive request.
    backup.Drive(folder, credential).check_folder()
    command(['gh', 'secret', 'set', 'GDRIVE_BACKUP_CREDENTIALS', '--repo', REPOSITORY,
             '--env', 'repository-backup'], json.dumps(credential))
    command(['gh', 'variable', 'set', 'GDRIVE_BACKUP_FOLDER_ID', '--repo', REPOSITORY], folder)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--authorize-folder', action='store_true',
                        help='Use Google Picker to authorize only the intended existing folder; no GitHub writes')
    mode.add_argument('--verify', type=dt.date.fromisoformat, metavar='YYYY-MM-DD',
                        help='Read-only real Drive download/restore drill; does not set GitHub configuration')
    args = parser.parse_args()
    try:
        if not sys.stdin.isatty():
            raise ValueError('Use an interactive trusted terminal for hidden input.')
        print('Use only the approved development account and repository-specific OAuth app; review TECHNICAL_SETUP.md first.')
        remote = input('Repository-specific drive.file rclone remote name [gdrive-mounir-ca]: ').strip() or 'gdrive-mounir-ca'
        folder = getpass.getpass('Existing github-backups folder ID (hidden): ').strip()
        client_file = input('Downloaded OAuth desktop client JSON path (outside the repository): ').strip()
        if args.authorize_folder:
            import backup
            from authorize_backup_folder import authorize
            drive = backup.Drive(folder, load_credential(remote, client_file))
            key = getpass.getpass('Project-specific restricted Picker API key (hidden): ').strip()
            number = getpass.getpass('Same OAuth project numeric project number (hidden): ').strip()
            authorize(drive, key, number)
            return 0
        if args.verify:
            import backup
            drive = backup.Drive(folder, load_credential(remote, client_file))
            drive.check_folder()
            records = backup.inventory(drive.list(), folder, dt.datetime.now(dt.timezone.utc).date())
            item = records[args.verify.isoformat()]
            backup.require(item['appProperties']['verified'] == 'true', 'Snapshot is incomplete.')
            with tempfile.TemporaryDirectory() as temp:
                backup.verify_remote(drive, item, dt.datetime.now(dt.timezone.utc).date(), Path(temp))
            print(f"Restore drill passed: {args.verify}; SHA-256 {item['appProperties']['sha256']}")
            return 0
        configure(remote, folder, client_file)
        print('Protected credential and repository destination variable configured. No backup has run yet.')
        return 0
    except Exception:
        print('Secure setup failed. Check trusted local rclone/gh access and documented configuration; '
              'never paste credentials in chat. One setting may have succeeded; rerunning is safe.', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
