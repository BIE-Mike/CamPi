"""Offline checks for viewer access, paging and 24-hour filtering."""
import json
import sqlite3
import tempfile
import time
from pathlib import Path
from unittest.mock import patch

import ipad_live as viewer
import telemetry


class Request:
    client_address = ('localhost', 0)
    headers = {}
    path = '/metrics/7'

    def reply(self, body=b'', typ='', status=200, **kwargs):
        return status, body


with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    live = root / 'live'
    live.mkdir()
    (live / 'token').write_text('test-session')
    cameras = [dict(camera=f'Camera {i}', mac=f'fixture-{i}') for i in range(8)]
    t = int(time.time())
    samples = [dict(at=t, interface='eth0', pcb=44, signal=-96)]
    req = Request()
    with patch.object(viewer, 'D', live), patch.object(viewer, 'allowed') as allowed, \
         patch.object(viewer, 'rows', return_value=cameras), \
         patch.object(telemetry, 'read', return_value={'fixture-7': {'samples': samples}}):
        allowed.return_value = False
        assert viewer.H.do_GET(req)[0] == 403
        allowed.return_value = True
        assert viewer.H.do_GET(req)[0] == 401
        req.headers = {'Cookie': '__Host-view=test-session'}
        assert json.loads(viewer.H.do_GET(req)[1])['loss'] == []
        db = sqlite3.connect(root / 'performance.sqlite')
        db.execute('create table samples(mac text,t integer,lost integer)')
        db.executemany('insert into samples values(?,?,?)',
                       [('fixture-7', t, 1), ('fixture-7', t-90000, 5), ('fixture-0', t, 0)])
        db.commit()
        db.close()
        code, body = viewer.H.do_GET(req)
        data = json.loads(body)
        assert code == 200 and data['name'] == 'Camera 7'
        assert data['loss'] == [[t, 20]] and data['points'] == [[t, 44, None]]
        assert data['link'] == 'Ethernet'
        for req.path in ['/metrics/-1', '/metrics/8', '/metrics/1/2']:
            assert viewer.H.do_GET(req)[0] == 404
print('PASS paired viewer history, second page, time window and invalid selectors')
