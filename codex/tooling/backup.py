#!/usr/bin/env python3
"""Daily verified Git mirror snapshots. No third-party Python dependencies."""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request

REPOSITORY = 'maswad1/mounir.ca'
SOURCE = f'https://github.com/{REPOSITORY}.git'
FORMAT = 'mounir-ca-mirror-v1'
PREFIX = 'mounir-ca-git-mirror-'
NAME = re.compile(r'^mounir-ca-git-mirror-(\d{4}-\d{2}-\d{2})\.tar\.gz$')
FIELDS = 'id,name,mimeType,parents,trashed,size,md5Checksum,appProperties'
API = 'https://www.googleapis.com/drive/v3/files'
DRIVE_SCOPE = 'https://www.googleapis.com/auth/drive.file'


class BackupError(Exception):
    """Public-safe failure; never include provider responses or credentials."""


class DriveHTTPError(BackupError):
    def __init__(self, status):
        super().__init__('Drive request denied or failed; no further retention.')
        self.status = status


def require(condition, message):
    if not condition:
        raise BackupError(message)


def git(*args, cwd=None):
    p = subprocess.run(['git', '-c', 'core.hooksPath=/dev/null', *map(str, args)],
                       cwd=cwd, capture_output=True, text=True)
    require(p.returncode == 0, 'Git operation failed; no retention performed.')
    return p.stdout.strip()


def digest(path, algorithm='sha256'):
    with path.open('rb') as f:
        return hashlib.file_digest(f, algorithm).hexdigest()


def refs(repo):
    return git('--git-dir', repo, 'for-each-ref', '--format=%(refname) %(objectname)').splitlines()


def create_archive(root, day, source=SOURCE):
    mirror = root / 'repo.git'
    git('clone', '--mirror', '--no-hardlinks', source, mirror)
    git('--git-dir', mirror, 'fsck', '--full', '--strict')
    manifest = {'format': FORMAT, 'repository': REPOSITORY, 'date': day,
                'refs': refs(mirror), 'head': git('--git-dir', mirror, 'symbolic-ref', 'HEAD')}
    # Store only the public source URL; no local paths or auth-bearing clone URLs.
    git('--git-dir', mirror, 'config', 'remote.origin.url', SOURCE)
    (root / 'backup.json').write_text(json.dumps(manifest, sort_keys=True))
    archive = root / f'{PREFIX}{day}.tar.gz'
    with tarfile.open(archive, 'w:gz') as tar:
        tar.add(mirror, arcname='repo.git')
        tar.add(root / 'backup.json', arcname='backup.json')
    verify_restore(archive, day)
    return archive


def verify_restore(archive, day):
    """Extract untrusted bytes safely, fsck all refs, then clone an actual worktree."""
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        with tarfile.open(archive, 'r:gz') as tar:
            members = tar.getmembers()
            require(all(m.name == 'backup.json' or m.name == 'repo.git' or
                        m.name.startswith('repo.git/') for m in members), 'Unexpected archive member.')
            require(all(m.isfile() or m.isdir() for m in members), 'Archive contains links or special files.')
            tar.extractall(root, filter='data')
        manifest = json.loads((root / 'backup.json').read_text())
        require(manifest.get('format') == FORMAT and manifest.get('repository') == REPOSITORY
                and manifest.get('date') == day, 'Archive identity mismatch.')
        mirror = root / 'repo.git'
        require(git('--git-dir', mirror, 'rev-parse', '--is-bare-repository') == 'true', 'Not a Git mirror.')
        git('--git-dir', mirror, 'fsck', '--full', '--strict')
        require(refs(mirror) == manifest['refs'], 'Restored refs differ from manifest.')
        require(git('--git-dir', mirror, 'symbolic-ref', 'HEAD') == manifest['head'], 'Restored HEAD differs.')
        git('clone', '--no-local', mirror, root / 'recovered')
        git('fsck', '--full', '--strict', cwd=root / 'recovered')
        # Git clone does not execute hooks from the archived bare repository.
        require(git('rev-parse', 'HEAD', cwd=root / 'recovered') ==
                git('--git-dir', mirror, 'rev-parse', 'HEAD'), 'Restored checkout differs.')


def snapshot(item, folder, today):
    """Recognize only our exact format AND provenance, never arbitrary Drive files."""
    match = NAME.fullmatch(item.get('name', ''))
    if not match:
        return None
    try:
        day = dt.date.fromisoformat(match[1])
    except ValueError:
        return None
    p = item.get('appProperties', {})
    if p.get('format') != FORMAT or p.get('repository') != REPOSITORY:
        return None
    require(item.get('parents') == [folder] and not item.get('trashed'), 'Snapshot escaped dedicated folder.')
    require(item.get('mimeType') == 'application/gzip', 'Snapshot MIME type mismatch.')
    require(day <= today and p.get('date') == day.isoformat(), 'Snapshot date mismatch or future date.')
    require(re.fullmatch(r'[a-f0-9]{64}', p.get('sha256', '')), 'Snapshot checksum missing.')
    require(p.get('verified') in ('true', 'false'), 'Snapshot completion state invalid.')
    return day.isoformat()


def inventory(items, folder, today):
    records = {}
    for item in items:
        day = snapshot(item, folder, today)
        if day:
            require(day not in records, 'Duplicate daily snapshots; resolve manually before retention.')
            records[day] = item
    return records


def retention_plan(items, folder, today):
    records = inventory(items, folder, today)
    successful = sorted((day for day, item in records.items()
                         if item['appProperties']['verified'] == 'true'), reverse=True)
    return [records[day] for day in successful[7:]]


class Drive:
    def __init__(self, folder, credential, purpose='backup'):
        require(re.fullmatch(r'[A-Za-z0-9_-]+', folder), 'Missing or invalid destination variable.')
        require(credential.get('type') == 'authorized_user', 'Use restricted authorized-user credentials.')
        require(all(credential.get(k) for k in ('client_id', 'client_secret', 'refresh_token')),
                'OAuth credential is incomplete.')
        require(purpose in ('backup', 'isolation-test') and credential.get('purpose') == purpose,
                'Credential purpose mismatch; never use the backup token for isolation tests.')
        require(credential.get('repository') == REPOSITORY, 'Credential belongs to another repository.')
        require(credential.get('scopes') == [DRIVE_SCOPE], 'Only drive.file scope is allowed.')
        require(credential.get('project_id'), 'Use a separate OAuth project for this repository.')
        if purpose == 'isolation-test':
            require(credential.get('production_client_id') and
                    credential['client_id'] != credential['production_client_id'],
                    'Isolation tests require a separate test-only OAuth client.')
            require(credential.get('production_project_id') and
                    credential['project_id'] != credential['production_project_id'],
                    'Isolation tests require a separate test-only OAuth project.')
            require(credential.get('production_folder_id') and
                    folder != credential['production_folder_id'],
                    'Isolation tests must not use the production backup destination.')
        self.folder = folder
        self.credential = credential
        self.token = None
        self.expiry = 0

    @staticmethod
    def raw(method, url, data=None, headers=None, attempts=4, destination=None):
        for attempt in range(attempts):
            status = None
            try:
                request = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
                with urllib.request.urlopen(request, timeout=180) as response:
                    if destination:
                        with destination.open('wb') as f:
                            while chunk := response.read(1024 * 1024):
                                f.write(chunk)
                        return {}, response.headers
                    payload = response.read()
                    return (json.loads(payload) if payload else {}), response.headers
            except urllib.error.HTTPError as error:
                status = error.code
                error.close()
                retry = status in (429, 500, 502, 503, 504)
            except (urllib.error.URLError, TimeoutError, OSError):
                retry = True
            if not retry or attempt == attempts - 1:
                if status is not None:
                    raise DriveHTTPError(status)
                raise BackupError('Drive network request failed; no further retention.')
            time.sleep(2 ** attempt)

    def access_token(self):
        if time.time() >= self.expiry:
            form = {k: self.credential[k] for k in ('client_id', 'client_secret', 'refresh_token')}
            form['grant_type'] = 'refresh_token'
            response, _ = self.raw('POST', 'https://oauth2.googleapis.com/token',
                                   urllib.parse.urlencode(form).encode(),
                                   {'Content-Type': 'application/x-www-form-urlencoded'})
            require(response.get('access_token'), 'OAuth refresh returned no access token.')
            # Inspect the provider's actual refreshed grant, not a local config
            # label. Do not downscope a broad refresh token to disguise its grant.
            require(set(response.get('scope', '').split()) == {DRIVE_SCOPE},
                    'Provider did not confirm drive.file-only authorization; revoke and reauthorize.')
            self.token = response['access_token']
            self.expiry = time.time() + int(response.get('expires_in', 3600)) - 60
        return self.token

    def request(self, method, url, body=None, **kwargs):
        headers = {'Authorization': f'Bearer {self.access_token()}'}
        if body is not None:
            headers['Content-Type'] = 'application/json'
        return self.raw(method, url, json.dumps(body).encode() if body is not None else None,
                        headers, **kwargs)

    def metadata(self, file_id):
        require(re.fullmatch(r'[A-Za-z0-9_-]+', file_id), 'Invalid Drive object ID.')
        return self.request('GET', f'{API}/{file_id}?fields={FIELDS}')[0]

    def check_folder(self):
        item = self.metadata(self.folder)
        require(item['mimeType'] == 'application/vnd.google-apps.folder' and not item.get('trashed'),
                'Destination is not an active folder.')
        # Deliberately UNFILTERED by parent: a path filter is not isolation.
        # A fresh repository-specific app should see only the selected folder
        # and its own generated archives. Unexpected grants stop all writes.
        for visible in self.list(query='trashed = false'):
            if visible['id'] == self.folder:
                continue
            p = visible.get('appProperties', {})
            require(NAME.fullmatch(visible.get('name', '')) and
                    p.get('format') == FORMAT and p.get('repository') == REPOSITORY and
                    visible.get('parents') == [self.folder],
                    'OAuth app can see unexpected files; revoke unintended grants before activation.')

    def list(self, query=None):
        items, page = [], None
        while True:
            params = {'q': query or f"'{self.folder}' in parents and trashed = false",
                      'fields': f'nextPageToken,files({FIELDS})', 'pageSize': 1000}
            if page:
                params['pageToken'] = page
            result, _ = self.request('GET', f'{API}?{urllib.parse.urlencode(params)}')
            items.extend(result.get('files', []))
            page = result.get('nextPageToken')
            if not page:
                return items

    def upload(self, archive, properties):
        body = {'name': archive.name, 'parents': [self.folder], 'mimeType': 'application/gzip',
                'appProperties': properties}
        _, headers = self.request('POST', 'https://www.googleapis.com/upload/drive/v3/files?uploadType=resumable',
                                  body, attempts=1)
        url = headers.get('Location', '')
        require(url.startswith('https://www.googleapis.com/upload/drive/'), 'Unexpected upload endpoint.')
        # Streaming single PUT: do not blindly retry an uncertain create. A rerun
        # finds the dated file and verifies it rather than uploading a duplicate.
        with archive.open('rb') as f:
            self.raw('PUT', url, f, {'Authorization': f'Bearer {self.access_token()}',
                     'Content-Type': 'application/gzip', 'Content-Length': str(archive.stat().st_size)}, attempts=1)

    def download(self, item, path):
        self.request('GET', f"{API}/{item['id']}?alt=media", destination=path)

    def mark_verified(self, item):
        properties = dict(item['appProperties'], verified='true')
        self.request('PATCH', f"{API}/{item['id']}", {'appProperties': properties})

    def trash(self, item):
        # Recheck exact ID, direct parent, provenance and checksum immediately
        # before recoverable trash; never recurse, hard-delete, or delete by glob.
        current = self.metadata(item['id'])
        require(current == item, 'Snapshot changed before retention; stopping.')
        self.request('PATCH', f"{API}/{item['id']}", {'trashed': True})
        require(self.metadata(item['id']).get('trashed'), 'Trash verification failed.')


def verify_remote(drive, item, today, root):
    day = snapshot(item, drive.folder, today)
    require(day, 'Remote file lacks backup provenance.')
    downloaded = root / 'downloaded.tar.gz'
    drive.download(item, downloaded)
    require(downloaded.stat().st_size == int(item['size']), 'Remote size mismatch.')
    require(digest(downloaded, 'md5') == item['md5Checksum'], 'Drive MD5 checksum mismatch.')
    require(digest(downloaded) == item['appProperties']['sha256'], 'Remote SHA-256 checksum mismatch.')
    verify_restore(downloaded, day)
    return day


def backup(drive, today, source=SOURCE, clock=None):
    clock = clock or (lambda: dt.datetime.now(dt.timezone.utc).date())
    require(clock() == today, 'UTC date changed; rerun for the current day.')
    drive.check_folder()
    day = today.isoformat()
    name = f'{PREFIX}{day}.tar.gz'
    items = drive.list()
    records = inventory(items, drive.folder, today)
    require(not any(i.get('name') == name and i.get('id') != records.get(day, {}).get('id')
                    for i in items), 'Daily filename collision; refusing to overwrite.')
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        if day not in records:
            print(f'{day}: creating full mirror and testing local restore', flush=True)
            archive = create_archive(root, day, source)
            properties = {'format': FORMAT, 'repository': REPOSITORY, 'date': day,
                          'sha256': digest(archive), 'verified': 'false'}
            drive.upload(archive, properties)
            records = inventory(drive.list(), drive.folder, today)
            require(day in records and records[day]['appProperties'] == properties,
                    'Upload readback mismatch; no retention performed.')
        print(f'{day}: verifying remote checksums and full restore', flush=True)
        item = records[day]
        verify_remote(drive, item, today, root)
        require(clock() == today, 'UTC date changed; preserve snapshots and rerun.')
        if item['appProperties']['verified'] != 'true':
            drive.mark_verified(item)
        items = drive.list()
        records = inventory(items, drive.folder, today)
        expected = dict(item, appProperties=dict(item['appProperties'], verified='true'))
        require(records.get(day) == expected,
                'Completion readback failed; no retention performed.')
        # Re-read and restore every snapshot we intend to KEEP, before any trash.
        # Old incomplete uploads and unrelated files are never retention candidates.
        retained = sorted((d for d, i in records.items() if i['appProperties']['verified'] == 'true'),
                          reverse=True)[:7]
        for retained_day in retained:
            if retained_day != day:
                verify_remote(drive, records[retained_day], today, root)
        require(clock() == today, 'UTC date changed; no retention performed.')
        plan = retention_plan(items, drive.folder, today)
        for old in plan:
            drive.trash(old)
            print(f"Trashed verified snapshot {old['appProperties']['date']}", flush=True)
        print(f'{day}: SUCCESS; remote restore verified; {len(retained)} successful daily snapshots retained', flush=True)


def main():
    try:
        credentials = json.loads(os.environ.get('GDRIVE_BACKUP_CREDENTIALS', '{}'))
        drive = Drive(os.environ.get('GDRIVE_BACKUP_FOLDER_ID', ''), credentials)
        backup(drive, dt.datetime.now(dt.timezone.utc).date())
    except Exception as error:
        # Never print raw HTTP responses, credentials, IDs, exceptions or tracebacks.
        message = str(error) if isinstance(error, BackupError) else 'Backup failed during validation or restore.'
        print(f'::error::{message}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
