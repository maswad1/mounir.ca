#!/usr/bin/env python3
"""Owner-operated Google Picker authorization of ONE preselected existing folder.

Called by configure_backup.py; never run in CI. Uses a project-specific key/app
and drive.file-only access token. No credentials, IDs or requests are logged.
"""
import json
import re
import secrets
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer

from backup import BackupError, require


def picker_html(token, api_key, project_number, expected, origin, callback):
    config = json.dumps({'token': token, 'key': api_key, 'appId': project_number,
                         'expected': expected, 'origin': origin, 'callback': callback}).replace('<', '\\u003c')
    return '''<!doctype html><meta charset="utf-8"><title>Authorize Mounir.ca backup folder</title>
<h1>Authorize the approved backup folder</h1>
<p>Select only the exact approved folder. Do not select parent or sibling folders.
If the wrong folder is selected, revoke this app's grant and start again.</p>
<button id="open" disabled>Choose approved folder in Google Picker</button><p id="status" role="status"></p>
<script src="https://apis.google.com/js/api.js"></script><script>
const cfg = ''' + config + ''';
const status = document.getElementById('status');
gapi.load('picker', () => { document.getElementById('open').disabled = false; });
document.getElementById('open').onclick = () => {
 const view = new google.picker.DocsView(google.picker.ViewId.FOLDERS)
   .setIncludeFolders(true).setSelectFolderEnabled(true);
 new google.picker.PickerBuilder().setAppId(cfg.appId).setDeveloperKey(cfg.key)
   .setOAuthToken(cfg.token).setOrigin(cfg.origin).addView(view)
   .setSelectableMimeTypes('application/vnd.google-apps.folder')
   .setCallback(async data => {
     if (data.action !== google.picker.Action.PICKED) return;
     const selected = data.docs?.[0]?.id;
     const ok = selected === cfg.expected;
     await fetch(cfg.callback, {method:'POST', headers:{'Content-Type':'application/json'},
       body:JSON.stringify({selected})});
     status.textContent = ok ? 'Selection received. Check your terminal for provider verification.' :
       'WRONG FOLDER: revoke this app grant in Google account security before proceeding.';
   }).build().setVisible(true);
};
</script>'''


def authorize(drive, api_key, project_number, timeout=300):
    require(re.fullmatch(r'\d+', project_number), 'Use this OAuth project\'s numeric project number.')
    require(api_key, 'A project-specific restricted Google Picker API key is required.')
    token = drive.access_token()  # Provider checks effective scope first.
    nonce = secrets.token_urlsafe(32)
    selected = []
    path = f'/{nonce}'
    page = b''
    origin = ''

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def reply(self, code, body=b''):
            self.send_response(code)
            self.send_header('Cache-Control', 'no-store')
            self.send_header('Referrer-Policy', 'strict-origin-when-cross-origin')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            self.reply(200, page) if self.path == path else self.reply(404)

        def do_POST(self):
            if self.path != path or self.headers.get('Origin') != origin:
                self.reply(403)
                return
            try:
                size = int(self.headers.get('Content-Length', '0'))
                require(0 < size <= 2048, 'Invalid picker response.')
                value = json.loads(self.rfile.read(size)).get('selected')
                require(isinstance(value, str), 'Missing picker selection.')
                selected.append(value)
                self.reply(200)
            except Exception:
                self.reply(400)

    with HTTPServer(('127.0.0.1', 8765), Handler) as server:
        origin = f'http://127.0.0.1:{server.server_port}'
        page = picker_html(token, api_key, project_number, drive.folder, origin, path).encode()
        print('Opening local Google Picker. Choose ONLY the approved folder; close this tab afterwards.')
        require(webbrowser.open(origin + path), 'Open a trusted local browser before folder authorization.')
        server.timeout = 1
        deadline = time.monotonic() + timeout
        while not selected and time.monotonic() < deadline:
            server.handle_request()
    require(selected and selected[0] == drive.folder,
            'Selection failed or mismatched; revoke any incorrect app grant before retrying.')
    drive.check_folder()
    print('Approved folder is accessible with drive.file-only authorization. No backup was uploaded.')
