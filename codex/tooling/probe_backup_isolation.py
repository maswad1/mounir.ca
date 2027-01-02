#!/usr/bin/env python3
"""Owner-run live isolation probe with separate test-only OAuth credentials.

Never loads the production refresh token or writes GitHub secrets. The private
plan and client JSON stay outside the repository. Negative PATCH probes require
explicitly disposable controls; no real backup or personal document is mutated.
"""
import argparse
import datetime as dt
import getpass
import json
from pathlib import Path
import re
import tempfile
import uuid

import backup as b
from configure_backup import load_credential

CATEGORIES = {'sibling_folder', 'other_project_backup', 'test_spreadsheet', 'personal_drive'}


def validate_plan(plan, credential):
    b.require(plan.get('owner_verified_existing_controls') is True,
              'Owner must independently verify control existence; 404 for a mistyped ID proves nothing.')
    controls = plan.get('negative_controls', [])
    b.require({c.get('category') for c in controls} == CATEGORIES and len(controls) == len(CATEGORIES),
              'Provide one owner-approved disposable control per required category.')
    ids = [plan.get('test_folder_id'), plan.get('production_folder_id')] + [c.get('id') for c in controls]
    b.require(all(isinstance(i, str) and re.fullmatch(r'[A-Za-z0-9_-]+', i) for i in ids)
              and len(set(ids)) == len(ids), 'Control IDs must be valid, distinct and outside the test folder.')
    b.require(all(c.get('disposable') is True for c in controls),
              'Negative mutation checks require explicitly disposable controls, never real originals or backups.')
    credential = dict(credential, production_client_id=plan.get('production_client_id'),
                      production_project_id=plan.get('production_project_id'),
                      production_folder_id=plan['production_folder_id'])
    return b.Drive(plan['test_folder_id'], credential, purpose='isolation-test')


def expect_not_found(operation):
    try:
        operation()
    except b.DriveHTTPError as error:
        # A generic 403 can mean quota/policy, not isolation. Only actual 404
        # after a successful authenticated positive request is accepted here.
        b.require(error.status == 404, 'Isolation denial was inconclusive; investigate before activation.')
        return
    raise b.BackupError('Isolation FAILED: a protected object was accessible; a disposable control may have changed.')


def run_probe(drive, plan):
    drive.check_folder()  # Actual scope + unfiltered provider visibility guard.
    # Actual production folder is read-only negative control. Never PATCH it.
    expect_not_found(lambda: drive.metadata(plan['production_folder_id']))
    for control in plan['negative_controls']:
        file_id = control['id']
        expect_not_found(lambda: drive.metadata(file_id))
        # Only owner-created disposable canaries: safe if a permission test
        # unexpectedly succeeds, and never trash/overwrite real user data.
        expect_not_found(lambda: drive.request('PATCH', f'{b.API}/{file_id}',
                                              {'description': 'Mounir.ca disposable isolation control'}))
        print(f"Denied read/update: {control['category']}", flush=True)
    b.require({i['id'] for i in drive.list(query='trashed = false')} <= {drive.folder},
              'Test app has unexpected visible files; use a fresh test-only app/folder.')
    day = dt.datetime.now(dt.timezone.utc).date().isoformat()
    run_id = uuid.uuid4().hex
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        source = root / 'fixture-source'
        b.git('init', '-b', 'main', source)
        (source / 'fixture.txt').write_text('Synthetic isolation/restore fixture; no owner data.\n')
        b.git('add', '.', cwd=source)
        b.git('-c', 'user.name=Backup fixture', '-c', 'user.email=fixture@example.invalid',
              'commit', '-m', 'Synthetic restore fixture', cwd=source)
        b.git('tag', 'fixture-v1', cwd=source)
        archive = b.create_archive(root, day, str(source))
        props = {'format': b.FORMAT, 'repository': b.REPOSITORY, 'date': day,
                 'sha256': b.digest(archive), 'verified': 'false',
                 'purpose': 'isolation-test', 'probe_run': run_id}
        drive.upload(archive, props)
        matches = [i for i in drive.list() if i.get('appProperties') == props]
        b.require(len(matches) == 1, 'Probe upload readback mismatch; preserve files for investigation.')
        item = matches[0]
        b.verify_remote(drive, item, dt.date.fromisoformat(day), root)
        drive.mark_verified(item)
        verified = drive.metadata(item['id'])
        b.require(verified == dict(item, appProperties=dict(props, verified='true')),
                  'Probe completion metadata changed; no trash attempted.')
        drive.trash(verified)  # Only exact freshly-created file and current run.
        print('PASS: scoped upload/list/download/checksums/Git restore/recoverable trash', flush=True)
    print('Test-only credential evidence; production manual and scheduled verification are still required.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--authorize-folder', action='store_true', help='Authorize only the test folder via Picker first')
    args = parser.parse_args()
    try:
        import sys
        b.require(sys.stdin.isatty(), 'Use a trusted interactive terminal for hidden inputs.')
        remote = input('Separate test-only drive.file rclone remote name: ').strip()
        client = input('Separate test-only Desktop client JSON path outside repository: ').strip()
        private_plan = input('Owner-approved private isolation plan JSON path outside repository: ').strip()
        plan = json.loads(Path(private_plan).read_text())
        drive = validate_plan(plan, load_credential(remote, client, purpose='isolation-test'))
        if args.authorize_folder:
            from authorize_backup_folder import authorize
            key = getpass.getpass('Test project restricted Picker API key (hidden): ').strip()
            number = getpass.getpass('Test OAuth numeric project number (hidden): ').strip()
            authorize(drive, key, number)
        else:
            run_probe(drive, plan)
        return 0
    except Exception:
        import sys
        print('::error::Isolation probe did not pass. Check private configuration, scope and authorization. '
              'A disposable control may have changed; preserve evidence and never broaden scopes.', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
