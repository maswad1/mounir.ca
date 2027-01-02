"""Offline safety fixtures: no real credentials, external services, or real deletions; loopback callback only."""
import contextlib
import copy
import datetime as dt
import importlib.util
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile
import unittest
from unittest.mock import patch
import urllib.error

spec = importlib.util.spec_from_file_location('backup', Path(__file__).parents[1] / 'tooling/backup.py')
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)
sys.modules['backup'] = b
TODAY = dt.date(2027, 1, 10)
FOLDER = 'fixture-only-folder'


def credential(purpose='backup'):
    value = {'type': 'authorized_user', 'client_id': 'fixture', 'client_secret': 'fixture',
             'refresh_token': 'fixture', 'repository': b.REPOSITORY, 'purpose': purpose,
             'scopes': [b.DRIVE_SCOPE], 'project_id': 'fixture-project'}
    if purpose == 'isolation-test':
        value.update(production_client_id='production-client', production_project_id='production-project',
                     production_folder_id='production-folder')
    return value


def record(day, verified='true', **changes):
    item = {'id': f'fixture-{day}', 'name': f'{b.PREFIX}{day}.tar.gz', 'parents': [FOLDER],
            'mimeType': 'application/gzip', 'trashed': False, 'size': '1', 'md5Checksum': '0' * 32,
            'appProperties': {'format': b.FORMAT, 'repository': b.REPOSITORY, 'date': day,
                              'sha256': '0' * 64, 'verified': verified}}
    item.update(changes)
    return item


class FakeDrive:
    def __init__(self, root):
        self.folder = FOLDER
        self.root = root
        self.items = []
        self.uploads = 0
        self.trashed = []
        self.fail = None

    def check_folder(self):
        if self.fail == 'folder':
            raise b.BackupError('Fixture folder failure')

    def list(self):
        return copy.deepcopy([i for i in self.items if not i['trashed']])

    def upload(self, archive, properties):
        if self.fail == 'upload':
            raise b.BackupError('Fixture upload failure')
        self.uploads += 1
        item = record(properties['date'], 'false', size=str(archive.stat().st_size),
                      md5Checksum=b.digest(archive, 'md5'), appProperties=copy.deepcopy(properties))
        shutil.copyfile(archive, self.root / item['id'])
        self.items.append(item)

    def download(self, item, path):
        if self.fail == 'download':
            raise b.BackupError('Fixture download failure')
        shutil.copyfile(self.root / item['id'], path)
        if self.fail == 'corrupt':
            with path.open('ab') as f:
                f.write(b'corrupt')

    def mark_verified(self, item):
        if self.fail == 'mark':
            raise b.BackupError('Fixture completion failure')
        next(i for i in self.items if i['id'] == item['id'])['appProperties']['verified'] = 'true'

    def trash(self, item):
        self.trashed.append(item['id'])
        next(i for i in self.items if i['id'] == item['id'])['trashed'] = True


class RetentionTests(unittest.TestCase):
    def test_latest_seven_successes_across_gaps(self):
        days = ['2026-12-20', '2026-12-22', '2026-12-24', '2026-12-26', '2027-01-01',
                '2027-01-03', '2027-01-06', '2027-01-10']
        items = [record(d) for d in days] + [record('2027-01-09', 'false')]
        self.assertEqual([i['appProperties']['date'] for i in b.retention_plan(items, FOLDER, TODAY)], days[:1])

    def test_seven_or_fewer_do_not_prune(self):
        self.assertEqual(b.retention_plan([record('2027-01-01')], FOLDER, TODAY), [])
        self.assertEqual(b.retention_plan([], FOLDER, TODAY), [])

    def test_unrelated_and_legacy_names_never_pruned(self):
        items = [record('2027-01-01', name=n) for n in ['notes.txt', '../escape.tar.gz',
            f'{b.PREFIX}2027-01-01T06-17-00Z.tar.gz', f'{b.PREFIX}2027-02-30.tar.gz',
            f'sub/{b.PREFIX}2027-01-01.tar.gz', f'{b.PREFIX}2027-01-01.tar.gz.bak']]
        items += [record('2027-01-02', appProperties={})]
        self.assertEqual(b.retention_plan(items, FOLDER, TODAY), [])

    def test_duplicates_abort(self):
        with self.assertRaises(b.BackupError):
            b.inventory([record('2027-01-01'), record('2027-01-01', id='other')], FOLDER, TODAY)

    def test_wrong_folder_future_and_missing_checksum_abort(self):
        for item in [record('2027-01-01', parents=['elsewhere']), record('2027-01-11'),
                     record('2027-01-01', trashed=True), record('2027-01-01', mimeType='text/plain')]:
            with self.subTest(item=item), self.assertRaises(b.BackupError):
                b.inventory([item], FOLDER, TODAY)
        item = record('2027-01-01')
        item['appProperties']['sha256'] = ''
        with self.assertRaises(b.BackupError):
            b.inventory([item], FOLDER, TODAY)


class IntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.root = Path(cls.temp.name)
        cls.source = cls.root / 'source'
        b.git('init', '-b', 'main', cls.source)
        (cls.source / 'example.txt').write_text('first version\n')
        b.git('add', '.', cwd=cls.source)
        b.git('-c', 'user.name=Fixture', '-c', 'user.email=fixture@example.invalid',
              'commit', '-m', 'fixture history', cwd=cls.source)
        b.git('tag', 'v1', cwd=cls.source)
        b.git('branch', 'other-branch', cwd=cls.source)
        b.git('update-ref', 'refs/notes/fixture', 'HEAD', cwd=cls.source)
        (cls.source / 'example.txt').write_text('second version\n')
        b.git('add', '.', cwd=cls.source)
        b.git('-c', 'user.name=Fixture', '-c', 'user.email=fixture@example.invalid',
              'commit', '-m', 'second fixture commit', cwd=cls.source)
        cls.archives = {}
        for n in range(1, 11):
            day = f'2027-01-{n:02}'
            work = cls.root / day
            work.mkdir()
            cls.archives[day] = b.create_archive(work, day, str(cls.source))

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def setUp(self):
        self.remote = tempfile.TemporaryDirectory()
        self.addCleanup(self.remote.cleanup)
        self.drive = FakeDrive(Path(self.remote.name))

    def seed(self, days, verified='true'):
        for day in days:
            archive = self.archives[day]
            self.drive.upload(archive, dict(record(day)['appProperties'], sha256=b.digest(archive), verified=verified))
            if verified == 'true':
                self.drive.mark_verified(self.drive.items[-1])
        self.drive.uploads = 0

    def run_backup(self):
        with contextlib.redirect_stdout(io.StringIO()):
            b.backup(self.drive, TODAY, str(self.source), clock=lambda: TODAY)

    def test_actual_mirror_restore_has_all_refs_and_history(self):
        path = self.archives['2027-01-10']
        b.verify_restore(path, '2027-01-10')
        with tarfile.open(path) as tar:
            manifest = json.load(tar.extractfile('backup.json'))
            config = tar.extractfile('repo.git/config').read().decode()
        self.assertEqual(manifest['refs'], b.refs(self.source / '.git'))
        self.assertEqual(len(manifest['refs']), 4)
        self.assertIn(b.SOURCE, config)
        self.assertNotIn(str(self.root), config)

    def test_upload_then_same_day_rerun_keeps_one_archive(self):
        self.run_backup()
        self.run_backup()
        self.assertEqual(self.drive.uploads, 1)
        self.assertEqual(len(self.drive.list()), 1)
        self.assertEqual(self.drive.items[0]['appProperties']['verified'], 'true')

    def test_successful_retention_uses_success_days_and_preserves_unrelated(self):
        self.seed([f'2027-01-{n:02}' for n in range(1, 10)])
        unrelated = record('2027-01-01', id='unrelated', name='private-notes.txt', appProperties={})
        self.drive.items.append(unrelated)
        self.run_backup()
        self.assertEqual(self.drive.trashed, ['fixture-2027-01-03', 'fixture-2027-01-02', 'fixture-2027-01-01'])
        self.assertIn(unrelated, self.drive.list())
        self.assertEqual(len(b.inventory(self.drive.list(), FOLDER, TODAY)), 7)

    def test_incomplete_prior_day_is_never_counted_or_pruned(self):
        self.seed(['2027-01-01'], 'false')
        self.run_backup()
        self.assertEqual(self.drive.trashed, [])
        self.assertEqual(self.drive.items[0]['appProperties']['verified'], 'false')

    def test_retry_after_uncertain_upload_adopts_valid_file_without_duplicate(self):
        self.seed(['2027-01-10'], 'false')
        self.run_backup()
        self.assertEqual(self.drive.uploads, 0)
        self.assertEqual(self.drive.items[0]['appProperties']['verified'], 'true')

    def test_failure_at_each_stage_preserves_old_snapshots(self):
        for failure in ['folder', 'upload', 'download', 'corrupt', 'mark']:
            with self.subTest(failure=failure):
                self.drive.items.clear()
                self.seed([f'2027-01-{n:02}' for n in range(1, 10)])
                self.drive.fail = failure
                with self.assertRaises(b.BackupError):
                    self.run_backup()
                self.assertEqual(self.drive.trashed, [])
                self.drive.fail = None

    def test_corrupt_retained_archive_prevents_all_retention(self):
        self.seed([f'2027-01-{n:02}' for n in range(1, 10)])
        (self.drive.root / 'fixture-2027-01-09').write_bytes(b'broken')
        with self.assertRaises(b.BackupError):
            self.run_backup()
        self.assertEqual(self.drive.trashed, [])

    def test_filename_collision_never_overwritten(self):
        self.drive.items.append(record('2027-01-10', appProperties={}))
        with self.assertRaises(b.BackupError):
            self.run_backup()
        self.assertEqual(self.drive.uploads, 0)
        self.assertEqual(self.drive.trashed, [])

    def test_corrupt_same_day_snapshot_is_never_replaced_or_pruned(self):
        self.seed(['2027-01-10'], 'false')
        (self.drive.root / 'fixture-2027-01-10').write_bytes(b'broken')
        with self.assertRaises(b.BackupError):
            self.run_backup()
        self.assertEqual(self.drive.uploads, 0)
        self.assertEqual(self.drive.trashed, [])

    def test_remote_checksum_mismatch_prevents_retention(self):
        self.seed(['2027-01-10'])
        for field in ['md5Checksum', 'sha256']:
            with self.subTest(field=field):
                original = copy.deepcopy(self.drive.items)
                if field == 'sha256':
                    self.drive.items[0]['appProperties'][field] = 'f' * 64
                else:
                    self.drive.items[0][field] = 'f' * 32
                with self.assertRaises(b.BackupError):
                    self.run_backup()
                self.assertEqual(self.drive.trashed, [])
                self.drive.items = original

    def test_date_rollover_blocks_completion_and_retention(self):
        self.seed([f'2027-01-{n:02}' for n in range(1, 10)])
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(b.BackupError):
            b.backup(self.drive, TODAY, str(self.source),
                     clock=iter([TODAY, TODAY + dt.timedelta(days=1)]).__next__)
        self.assertEqual(self.drive.trashed, [])
        self.assertEqual(self.drive.items[-1]['appProperties']['verified'], 'false')

    def test_completion_metadata_change_blocks_retention(self):
        self.seed([f'2027-01-{n:02}' for n in range(1, 10)])
        original = self.drive.mark_verified

        def changed(item):
            original(item)
            self.drive.items[-1]['md5Checksum'] = 'f' * 32

        with patch.object(self.drive, 'mark_verified', side_effect=changed), self.assertRaises(b.BackupError):
            self.run_backup()
        self.assertEqual(self.drive.trashed, [])

    def test_archive_wrong_date_or_unsafe_member_is_rejected(self):
        with self.assertRaises(b.BackupError):
            b.verify_restore(self.archives['2027-01-10'], '2027-01-09')
        path = self.drive.root / 'bad.tar.gz'
        for name in ['../escape', 'repo.git/../../escape']:
            with tarfile.open(path, 'w:gz') as tar:
                info = tarfile.TarInfo(name)
                info.size = 1
                tar.addfile(info, io.BytesIO(b'x'))
            with self.assertRaises((b.BackupError, tarfile.FilterError)):
                b.verify_restore(path, '2027-01-10')
        with tarfile.open(path, 'w:gz') as tar:
            info = tarfile.TarInfo('repo.git/link')
            info.type = tarfile.SYMTYPE
            info.linkname = '/tmp/elsewhere'
            tar.addfile(info)
        with self.assertRaises(b.BackupError):
            b.verify_restore(path, '2027-01-10')


class TransportTests(unittest.TestCase):
    def drive(self):
        return b.Drive(FOLDER, credential())

    def test_paginated_inventory_stays_within_dedicated_parent(self):
        drive = self.drive()
        with patch.object(drive, 'request', side_effect=[({'files': [record('2027-01-01')],
                           'nextPageToken': 'page2'}, {}), ({'files': []}, {})]) as request:
            self.assertEqual(len(drive.list()), 1)
        for call in request.call_args_list:
            params = b.urllib.parse.parse_qs(b.urllib.parse.urlsplit(call.args[1]).query)
            self.assertEqual(params['q'], [f"'{FOLDER}' in parents and trashed = false"])
        self.assertIn('pageToken=page2', request.call_args_list[1].args[1])

    def test_trash_rechecks_id_parent_and_metadata(self):
        drive = self.drive()
        item = record('2027-01-01')
        with patch.object(drive, 'metadata', return_value=record('2027-01-01', parents=['elsewhere'])), \
                patch.object(drive, 'request') as request:
            with self.assertRaises(b.BackupError):
                drive.trash(item)
            request.assert_not_called()
        with patch.object(drive, 'metadata', side_effect=[item, dict(item, trashed=True)]), \
                patch.object(drive, 'request') as request:
            drive.trash(item)
            self.assertEqual(request.call_args.args[0], 'PATCH')
            self.assertEqual(request.call_args.args[2], {'trashed': True})

    def test_transient_errors_retry_but_auth_errors_do_not(self):
        for status, count in [(429, 4), (503, 4), (401, 1), (403, 1)]:
            with self.subTest(status=status), \
                    patch.object(b.urllib.request, 'urlopen', side_effect=urllib.error.HTTPError(
                        'https://example.invalid', status, 'PRIVATE PROVIDER RESPONSE', {}, None)) as request, \
                    patch.object(b.time, 'sleep'):
                with self.assertRaises(b.BackupError) as error:
                    b.Drive.raw('GET', 'https://example.invalid')
                self.assertEqual(request.call_count, count)
                self.assertNotIn('PRIVATE', str(error.exception))

    def test_missing_configuration_fails_without_network(self):
        with patch.dict(b.os.environ, {}, clear=True), patch.object(b.urllib.request, 'urlopen') as request, \
                contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(b.main(), 1)
            request.assert_not_called()

    def test_unexpected_exceptions_do_not_leak_secrets(self):
        out = io.StringIO()
        with patch.object(b, 'Drive', side_effect=ValueError('PRIVATE TOKEN')), contextlib.redirect_stderr(out):
            self.assertEqual(b.main(), 1)
        self.assertNotIn('PRIVATE TOKEN', out.getvalue())


class ConfigurationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec = importlib.util.spec_from_file_location('configure_backup',
            Path(__file__).parents[1] / 'tooling/configure_backup.py')
        cls.c = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.c)

    def test_secret_and_variable_sent_only_via_stdin(self):
        credential = {'type': 'authorized_user', 'client_id': 'client',
                      'client_secret': 'PRIVATE-SECRET', 'refresh_token': 'PRIVATE-TOKEN'}
        with patch.object(self.c, 'load_credential', return_value=credential), \
                patch.object(self.c, 'command') as command, patch.object(b, 'Drive'):
            self.c.configure('gdrive-backup', FOLDER, '/private/client.json')
        for call in command.call_args_list:
            self.assertNotIn('PRIVATE', str(call.args[0]))
            self.assertNotIn(FOLDER, str(call.args[0]))
        self.assertIn('--env', command.call_args_list[0].args[0])
        self.assertIn('repository-backup', command.call_args_list[0].args[0])
        self.assertEqual(json.loads(command.call_args_list[0].args[1]), credential)
        self.assertEqual(command.call_args_list[1].args[1], FOLDER)

    def test_load_matching_custom_client_and_refresh_token(self):
        config = {'gdrive-backup': {'type': 'drive', 'scope': 'drive.file', 'client_id': 'fixture',
                  'token': json.dumps({'refresh_token': 'PRIVATE-TOKEN'})}}
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'client.json'
            path.write_text(json.dumps({'installed': {'client_id': 'fixture', 'client_secret': 'PRIVATE-SECRET', 'project_id': 'fixture-project'}}))
            with patch.object(self.c, 'command', return_value=json.dumps(config)):
                credential = self.c.load_credential('gdrive-backup', path)
            self.assertEqual(credential['refresh_token'], 'PRIVATE-TOKEN')
            self.assertEqual(credential['client_secret'], 'PRIVATE-SECRET')
            self.assertEqual(credential['scopes'], [b.DRIVE_SCOPE])
            self.assertEqual(credential['repository'], b.REPOSITORY)
            self.assertEqual(credential['purpose'], 'backup')
            self.assertEqual(credential['project_id'], 'fixture-project')
            config['gdrive-backup']['client_id'] = 'other-client'
            with patch.object(self.c, 'command', return_value=json.dumps(config)), self.assertRaises(ValueError):
                self.c.load_credential('gdrive-backup', path)

    def test_setup_failure_output_is_sanitized(self):
        out = io.StringIO()
        with patch.object(self.c.subprocess, 'run', return_value=subprocess.CompletedProcess(
                [], 1, 'PRIVATE-TOKEN', 'PRIVATE-TOKEN')):
            with self.assertRaises(ValueError) as error:
                self.c.command(['fixture'])
        self.assertNotIn('PRIVATE', str(error.exception))



class IsolationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        for name in ['configure_backup', 'probe_backup_isolation', 'authorize_backup_folder']:
            spec = importlib.util.spec_from_file_location(name, Path(__file__).parents[1] / f'tooling/{name}.py')
            module = importlib.util.module_from_spec(spec)
            sys.modules[name] = module
            spec.loader.exec_module(module)
            setattr(cls, name, module)

    def plan(self):
        return {'owner_verified_existing_controls': True, 'test_folder_id': FOLDER,
                'production_folder_id': 'production-folder',
                'production_client_id': 'production-client', 'production_project_id': 'production-project',
                'negative_controls': [{'category': c, 'id': f'fixture-{c}', 'disposable': True}
                                      for c in sorted(self.probe_backup_isolation.CATEGORIES)]}

    def test_old_broad_and_other_repository_credentials_rejected_before_network(self):
        for changes in [{'scopes': ['https://www.googleapis.com/auth/drive']}, {'purpose': 'isolation-test'},
                        {'repository': 'other/repository'}, {'project_id': ''}]:
            with self.subTest(changes=changes), patch.object(b.Drive, 'raw') as raw, self.assertRaises(b.BackupError):
                b.Drive(FOLDER, dict(credential(), **changes))
            raw.assert_not_called()

    def test_provider_effective_scope_required_not_local_config_label(self):
        for scope in ['', 'https://www.googleapis.com/auth/drive',
                      b.DRIVE_SCOPE + ' https://www.googleapis.com/auth/drive.readonly']:
            drive = b.Drive(FOLDER, credential())
            with self.subTest(scope=scope), patch.object(drive, 'raw', return_value=(
                    {'access_token': 'NEVER-PRINT', 'scope': scope}, {})) as raw, self.assertRaises(b.BackupError):
                drive.metadata(FOLDER)
            self.assertEqual(raw.call_count, 1)
            self.assertEqual(raw.call_args.args[1], 'https://oauth2.googleapis.com/token')
            self.assertNotIn('scope', b.urllib.parse.parse_qs(raw.call_args.args[2].decode()))

    def test_narrow_token_refresh_and_cache(self):
        drive = b.Drive(FOLDER, credential())
        with patch.object(drive, 'raw', return_value=({'access_token': 'fixture', 'scope': b.DRIVE_SCOPE}, {})) as raw:
            self.assertEqual(drive.access_token(), 'fixture')
            self.assertEqual(drive.access_token(), 'fixture')
            self.assertEqual(raw.call_count, 1)

    def test_unfiltered_visibility_rejects_sibling_even_when_parent_list_would_hide_it(self):
        drive = b.Drive(FOLDER, credential())
        with patch.object(drive, 'metadata', return_value={'mimeType': 'application/vnd.google-apps.folder'}), \
                patch.object(drive, 'list', return_value=[{'id': 'sibling', 'name': 'private-file'}]) as listing:
            with self.assertRaises(b.BackupError):
                drive.check_folder()
            listing.assert_called_once_with(query='trashed = false')

    def test_test_credential_project_client_and_folder_must_differ_from_production(self):
        probe = self.probe_backup_isolation
        with self.assertRaises(b.BackupError):
            probe.validate_plan(self.plan(), credential())
        for field, same in [('production_client_id', 'fixture'), ('production_project_id', 'fixture-project'),
                            ('production_folder_id', FOLDER)]:
            plan = self.plan()
            plan[field] = same
            with self.subTest(field=field), self.assertRaises(b.BackupError):
                probe.validate_plan(plan, credential('isolation-test'))

    def test_disposable_negative_controls_required_and_distinct(self):
        probe = self.probe_backup_isolation
        for change in ['real', 'missing', 'same']:
            plan = self.plan()
            if change == 'real':
                plan['negative_controls'][0]['disposable'] = False
            elif change == 'missing':
                plan['negative_controls'].pop()
            else:
                plan['negative_controls'][0]['id'] = FOLDER
            with self.subTest(change=change), self.assertRaises(b.BackupError):
                probe.validate_plan(plan, credential('isolation-test'))

    def test_generic_denials_are_not_false_isolation_evidence(self):
        probe = self.probe_backup_isolation
        for status in [401, 403, 429, 503]:
            with self.subTest(status=status), self.assertRaises(b.BackupError):
                probe.expect_not_found(lambda: (_ for _ in ()).throw(b.DriveHTTPError(status)))
        probe.expect_not_found(lambda: (_ for _ in ()).throw(b.DriveHTTPError(404)))
        with self.assertRaises(b.BackupError):
            probe.expect_not_found(lambda: {})

    def test_negative_probe_stops_before_upload_if_any_read_or_write_succeeds(self):
        probe = self.probe_backup_isolation
        for succeed in ['read', 'write']:
            drive = unittest.mock.Mock(folder=FOLDER)
            drive.list.return_value = []
            drive.metadata.side_effect = [b.DriveHTTPError(404),
                                         {} if succeed == 'read' else b.DriveHTTPError(404)]
            drive.request.return_value = {}
            with self.subTest(succeed=succeed), self.assertRaises(b.BackupError):
                probe.run_probe(drive, self.plan())
            drive.upload.assert_not_called()
            drive.trash.assert_not_called()

    def test_scope_loader_rejects_broad_rclone_before_secret_writes(self):
        c = self.configure_backup
        config = {'remote': {'type': 'drive', 'scope': 'drive', 'client_id': 'fixture'}}
        with patch.object(c, 'command', return_value=json.dumps(config)) as command, self.assertRaises(ValueError):
            c.configure('remote', FOLDER, '/fixture/missing-client.json')
        command.assert_called_once_with(['rclone', 'config', 'dump'])

    def test_picker_is_folder_only_origin_bound_and_safe_json(self):
        html = self.authorize_backup_folder.picker_html('token</script>', 'key', '123', FOLDER,
                                                       'http://127.0.0.1:8765', '/random-callback')
        self.assertNotIn('token</script>', html)
        self.assertIn('setOrigin(cfg.origin)', html)
        self.assertIn('setSelectFolderEnabled(true)', html)
        self.assertIn("setSelectableMimeTypes('application/vnd.google-apps.folder')", html)
        self.assertIn('selected === cfg.expected', html)



class ProbeLifecycleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        IsolationTests.setUpClass()

    def modules(self):
        return sys.modules['probe_backup_isolation'], sys.modules['authorize_backup_folder']

    def test_synthetic_upload_restore_and_exact_current_run_recoverable_trash(self):
        probe, _ = self.modules()

        class FixtureDrive(FakeDrive):
            def list(self, query=None):
                items = super().list()
                return items + [{'id': FOLDER}] if query else items

            def metadata(self, file_id):
                for item in self.items:
                    if item['id'] == file_id:
                        return copy.deepcopy(item)
                raise b.DriveHTTPError(404)

            def request(self, *args, **kwargs):
                raise b.DriveHTTPError(404)

        with tempfile.TemporaryDirectory() as temp, contextlib.redirect_stdout(io.StringIO()) as out:
            drive = FixtureDrive(Path(temp))
            probe.run_probe(drive, IsolationTests().plan())
        self.assertEqual(drive.uploads, 1)
        self.assertEqual(drive.trashed, [drive.items[0]['id']])
        self.assertEqual(drive.items[0]['appProperties']['purpose'], 'isolation-test')
        self.assertEqual(drive.items[0]['appProperties']['verified'], 'true')
        self.assertIn('Git restore/recoverable trash', out.getvalue())
        self.assertNotIn(FOLDER, out.getvalue())

    def test_control_existence_attestation_required(self):
        probe, _ = self.modules()
        plan = IsolationTests().plan()
        plan['owner_verified_existing_controls'] = False
        with self.assertRaises(b.BackupError):
            probe.validate_plan(plan, credential('isolation-test'))

    def test_picker_failure_or_wrong_selection_never_proceeds_to_folder_check(self):
        _, picker = self.modules()
        drive = unittest.mock.Mock(folder=FOLDER)
        drive.access_token.return_value = 'fixture-token'
        with patch.object(picker.webbrowser, 'open', return_value=False), contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaises(b.BackupError):
                picker.authorize(drive, 'fixture-key', '123')
        drive.check_folder.assert_not_called()

    def test_picker_loopback_callback_requires_nonce_origin_and_exact_folder(self):
        _, picker = self.modules()
        import threading
        import urllib.request
        import urllib.error
        from urllib.parse import urlsplit
        checks = []
        threads = []
        drive = unittest.mock.Mock(folder=FOLDER)
        drive.access_token.return_value = 'fixture-token'

        def browser(url):
            def worker():
                origin = f'http://{urlsplit(url).netloc}'
                for address, headers, expected in [
                    (origin + '/wrong', {'Origin': origin}, 403),
                    (url, {'Origin': 'https://untrusted.invalid'}, 403),
                    (url, {'Origin': origin}, 200),
                ]:
                    request = urllib.request.Request(address, data=json.dumps({'selected': FOLDER}).encode(),
                                                      headers=headers, method='POST')
                    try:
                        with urllib.request.urlopen(request, timeout=5) as response:
                            checks.append(response.status == expected)
                    except urllib.error.HTTPError as error:
                        checks.append(error.code == expected)
            thread = threading.Thread(target=worker)
            thread.start()
            threads.append(thread)
            return True

        with patch.object(picker.webbrowser, 'open', side_effect=browser), contextlib.redirect_stdout(io.StringIO()):
            picker.authorize(drive, 'fixture-key', '123', timeout=10)
        for thread in threads:
            thread.join(timeout=5)
        self.assertEqual(checks, [True, True, True])
        drive.check_folder.assert_called_once()


if __name__ == '__main__':
    unittest.main()
