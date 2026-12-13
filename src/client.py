"""Shared client: starts the local NetEase API server and calls it.

Based on @neteasecloudmusicapienhanced/api (MIT).
Original authors:
  - https://github.com/Binaryify/NeteaseCloudMusicApi
  - https://github.com/NeteaseCloudMusicApiEnhanced/api-enhanced
"""
import json, os, subprocess, time, urllib.parse, urllib.request, urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'http://127.0.0.1:3000'
PROXY = os.environ.get('https_proxy') or os.environ.get('HTTPS_PROXY') or ''


def get(path, params=None):
    p = dict(params or {})
    p['timestamp'] = str(int(time.time() * 1000))
    if PROXY:
        p['proxy'] = PROXY
    url = BASE + path + '?' + urllib.parse.urlencode(p)
    try:
        with urllib.request.urlopen(url, timeout=25) as r:
            return json.loads(r.read().decode('utf-8', 'replace'))
    except urllib.error.HTTPError as e:
        return json.loads(e.read().decode('utf-8', 'replace'))


class Server:
    def __enter__(self):
        env = dict(os.environ, HOST='127.0.0.1', PORT='3000')
        self.proc = subprocess.Popen(
            ['node', 'node_modules/@neteasecloudmusicapienhanced/api/app.js'],
            cwd=ROOT, env=env,
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(30):
            time.sleep(1)
            try:
                urllib.request.urlopen(BASE + '/', timeout=3)
                break
            except Exception:
                pass
        return self

    def __exit__(self, *args):
        self.proc.terminate()
