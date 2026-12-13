#!/usr/bin/env python3
"""QR login. Cookie is saved to ../cookie.txt (0600) and never printed."""
import base64, os, time
from client import Server, get, ROOT


def main():
    with Server():
        key = (get('/login/qr/key').get('data') or {}).get('unikey')
        if not key:
            print('获取二维码失败'); return
        data = get('/login/qr/create', {'key': key, 'qrimg': 'true'}).get('data') or {}
        img = data.get('qrimg') or ''
        if img.startswith('data:image'):
            out = os.path.join(ROOT, 'login-qr.png')
            with open(out, 'wb') as f:
                f.write(base64.b64decode(img.split(',', 1)[1]))
            print('二维码已保存到', out, '请用网易云 App 扫码确认')
        for _ in range(100):
            time.sleep(3)
            chk = get('/login/qr/check', {'key': key})
            code = chk.get('code')
            if code == 803:
                cookie = chk.get('cookie') or ''
                path = os.path.join(ROOT, 'cookie.txt')
                fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
                with os.fdopen(fd, 'w') as f:
                    f.write(cookie)
                print('登录成功，cookie 已保存到本地')
                return
            if code == 800:
                print('二维码已过期，请重新运行'); return
        print('等待超时')


if __name__ == '__main__':
    main()
