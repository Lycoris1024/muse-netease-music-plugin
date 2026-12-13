#!/usr/bin/env python3
"""Fetch playlists + listening record and print a small emotion report.

This is observation, not diagnosis. Calibrate against how you actually feel.
"""
import os
from collections import Counter
from client import Server, get, ROOT

# Very rough keyword hints, only for a first-glance observation.
SAD = ['想你', '遗憾', '冬天', '冷战', '哭', '孤独', '寂寞', '离开', '错过', 'sick', 'alone', 'sad']
WARM = ['爱你', '阳光', '快乐', 'dream', 'love', 'beam', 'only one', 'mama']


def main():
    cookie = open(os.path.join(ROOT, 'cookie.txt')).read().strip()
    with Server():
        profile = (get('/login/status', {'cookie': cookie}).get('data') or {}).get('profile') or {}
        uid = profile.get('userId')
        print('账号:', profile.get('nickname'))
        if not uid:
            print('登录已过期，请重新运行 npm run login'); return
        playlists = get('/user/playlist', {'uid': uid, 'limit': 50, 'cookie': cookie}).get('playlist') or []
        print(f'\n歌单 ({len(playlists)}):')
        for x in playlists:
            print(f"  {x.get('name')} | {x.get('trackCount')} 首")
        for typ, label in [(1, '最近一周'), (0, '全部时间')]:
            rec = get('/user/record', {'uid': uid, 'type': typ, 'cookie': cookie})
            songs = rec.get('weekData') or rec.get('allData') or []
            print(f'\n{label} Top 15:')
            artists = Counter()
            sad = warm = total = 0
            for s in songs:
                song = s.get('song') or {}
                name = song.get('name') or ''
                ars = [a.get('name', '') for a in song.get('ar') or []]
                for a in ars:
                    artists[a] += s.get('playCount') or 0
                total += s.get('playCount') or 0
                low = name.lower()
                if any(k in low for k in SAD):
                    sad += s.get('playCount') or 0
                if any(k in low for k in WARM):
                    warm += s.get('playCount') or 0
            for s in songs[:15]:
                song = s.get('song') or {}
                ars = '/'.join(a.get('name', '') for a in song.get('ar') or [])
                print(f"  {song.get('name')} | {ars} | {s.get('playCount')} 次")
            print('  高频艺人:', ', '.join(f'{a}({c})' for a, c in artists.most_common(5)))
            if total:
                print(f'  情绪关键词占比(粗略): 伤感向 {sad/total:.0%}, 温暖向 {warm/total:.0%}')


if __name__ == '__main__':
    main()
