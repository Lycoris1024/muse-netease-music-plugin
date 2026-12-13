#!/usr/bin/env python3
"""Like (collect) a song into '我喜欢的音乐' by song id.

Usage: python3 src/like.py <song_id>
Verified working 2026-12-13: /like returns code 200 and the song
appears in /likelist afterwards.
"""
import os, sys
from client import Server, get, ROOT


def main():
    if len(sys.argv) < 2:
        print('用法: python3 src/like.py <歌曲ID>'); return
    song_id = int(sys.argv[1])
    cookie = open(os.path.join(ROOT, 'cookie.txt')).read().strip()
    with Server():
        profile = (get('/login/status', {'cookie': cookie}).get('data') or {}).get('profile') or {}
        uid = profile.get('userId')
        before = get('/likelist', {'uid': uid, 'cookie': cookie}).get('ids') or []
        if song_id in before:
            print('已经在「我喜欢的音乐」里了'); return
        res = get('/like', {'id': song_id, 'like': 'true', 'cookie': cookie})
        after = get('/likelist', {'uid': uid, 'cookie': cookie}).get('ids') or []
        print('收藏结果 code:', res.get('code'),
              '| 收藏前', len(before), '首 -> 收藏后', len(after), '首',
              '| 已在列表:', song_id in after)


if __name__ == '__main__':
    main()
