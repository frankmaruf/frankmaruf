#!/usr/bin/env python3
"""Draws the last year of contributions as one bar per week.

Runs in .github/workflows/activity.yml with only the standard library. The
letter shapes come from activity_glyphs.json (Inter and Noto Sans Mono, both
under the SIL Open Font License), so the picture looks the same wherever it
is drawn.

  python3 activity.py OUT_DIR              asks GitHub (needs GITHUB_TOKEN)
  python3 activity.py OUT_DIR saved.json   draws from a saved API answer
"""
import datetime
import json
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = json.load(open(os.path.join(HERE, 'activity_glyphs.json')))
AMBER, GREEN = '#F2A01E', '#22B884'
THEMES = {
    'dark': dict(ink='#F0F3F6', sub='#A3ADB8', idle='#2C333D', bg0='#0B0E13', bg1='#141A23',
                 line='#2A313C', dot='#FFFFFF', dot_o=.055, glow=.20),
    'light': dict(ink='#12161C', sub='#545D68', idle='#DDE2E8', bg0='#FFFFFF', bg1='#F2F4F7',
                  line='#D5DBE3', dot='#12161C', dot_o=.05, glow=.16),
}
QUERY = ('query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{'
         'totalContributions weeks{contributionDays{date contributionCount}}}}}}')
MONTHS = 'JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split()


def fetch(login, token):
    body = json.dumps({'query': QUERY, 'variables': {'login': login}}).encode()
    req = urllib.request.Request('https://api.github.com/graphql', body,
                                 {'Authorization': 'bearer ' + token, 'User-Agent': 'profile-activity-chart'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def n(v):
    return f'{v:.1f}'.rstrip('0').rstrip('.')


def width(s, size, f, track=0):
    font = FONT[f]
    return sum(font['glyphs'][c][0] for c in s) * size / font['upm'] + track * size * (len(s) - 1)


def text(s, x, y, size, f, fill, track=0, anchor='start'):
    """s as outlines, baseline at (x, y)."""
    font = FONT[f]
    k = size / font['upm']
    if anchor != 'start':
        w = width(s, size, f, track)
        x -= w if anchor == 'end' else w / 2
    out, cur = [], 0
    for c in s:
        adv, d = font['glyphs'][c]
        if d:
            out.append(f'<path transform="translate({cur})" d="{d}"/>')
        cur += adv + round(track * font['upm'])
    return f'<g transform="translate({n(x)} {n(y)}) scale({k:.5f} -{k:.5f})" fill="{fill}">{"".join(out)}</g>'


def draw(weeks, total, theme, mobile):
    t = THEMES[theme]
    sums = [sum(d['contributionCount'] for d in w['contributionDays']) for w in weeks]
    days = [d for w in weeks for d in w['contributionDays']]
    active = sum(1 for d in days if d['contributionCount'])
    last = datetime.date.fromisoformat(days[-1]['date'])
    peak = max(sums) or 1
    pi = sums.index(max(sums))
    if mobile:
        W, H, P = 720, 452, 44
        x0, x1, base, top, cap, big, sub = P, W - P, 366, 256, 18, 88, 27
    else:
        W, H, P = 1280, 330, 56
        x0, x1, base, top, cap, big, sub = 452, W - P, 246, 100, 15, 96, 26
    o = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#dp)"/>'
         f'<circle cx="{W - P}" cy="0" r="{H}" fill="url(#gl)"/>']

    # top row: what this is, and how fresh
    ty = P + cap * .9
    o.append(f'<circle cx="{n(P + cap * .4)}" cy="{n(ty - cap * .36)}" r="{n(cap * .36)}" fill="{GREEN}"/>')
    o.append(text('LAST 12 MONTHS', P + cap * 1.3, ty, cap, 'mono', GREEN, .14))
    o.append(text(f'AS OF {last.day} {MONTHS[last.month - 1]} {last.year}', W - P, ty, cap, 'mono', t['sub'], .14, 'end'))

    # the number
    ny = ty + big * 1.22
    o.append(text(f'{total:,}', P - 3, ny, big, 'big', t['ink'], -.02))
    if mobile:
        nx = P + width(f'{total:,}', big, 'big', -.02) + 18
        o.append(text('contributions', nx, ny - sub * 1.15, sub, 'text', t['sub']))
        o.append(text(f'on {active} days', nx, ny, sub, 'text', t['sub']))
    else:
        o.append(text('contributions', P, ny + sub * 1.7, sub, 'text', t['sub']))
        o.append(text(f'on {active} days of the year', P, ny + sub * 3.0, sub, 'text', t['sub']))

    # one bar per week; square root height so one huge week does not flatten the rest
    step = (x1 - x0) / len(sums)
    bw = step * .62
    prev_month, last_label = None, -9
    for i, v in enumerate(sums):
        x = x0 + i * step + (step - bw) / 2
        f = math.sqrt(v / peak)
        h = max(bw * .6, (base - top) * f) if v else bw * .6
        fill, op = (t['idle'], 1) if not v else (AMBER, 1) if i == pi else (GREEN, .38 + .62 * f)
        o.append(f'<rect x="{n(x)}" y="{n(base - h)}" width="{n(bw)}" height="{n(h)}" rx="{n(bw / 2)}" fill="{fill}" fill-opacity="{op:.2f}"/>')
        month = datetime.date.fromisoformat(weeks[i]['contributionDays'][0]['date']).month
        if prev_month and month != prev_month and i - last_label >= 3 and x + width('MMM', cap, 'mono', .1) <= x1:
            o.append(text(MONTHS[month - 1], x, base + cap * 2.1, cap, 'mono', t['sub'], .1))
            last_label = i
        prev_month = month
    lx = min(max(x0 + pi * step + step / 2, x0 + 60), x1 - 60)
    o.append(text(f'{max(sums)} IN ONE WEEK', lx, top - cap * .9, cap, 'mono', AMBER, .1, 'middle'))

    defs = (f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["bg0"]}"/><stop offset="1" stop-color="{t["bg1"]}"/></linearGradient>'
            f'<pattern id="dp" width="28" height="28" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.5" fill="{t["dot"]}" opacity="{t["dot_o"]}"/></pattern>'
            f'<radialGradient id="gl"><stop offset="0" stop-color="{GREEN}" stop-opacity="{t["glow"]}"/><stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></radialGradient>'
            f'<clipPath id="fr"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="28"/></clipPath>')
    label = (f'{total:,} contributions in the last 12 months, on {active} days. One bar per week; '
             f'the busiest week had {max(sums)}. As of {last.day} {MONTHS[last.month - 1]} {last.year}.')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{label}"><defs>{defs}</defs>'
            f'<g clip-path="url(#fr)">{"".join(o)}</g>'
            f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="28" fill="none" stroke="{t["line"]}" stroke-width="2"/></svg>')


def main():
    out = sys.argv[1]
    if len(sys.argv) > 2:
        data = json.load(open(sys.argv[2]))
    else:
        data = fetch(os.environ['GITHUB_REPOSITORY_OWNER'], os.environ['GITHUB_TOKEN'])
    if data.get('errors'):
        sys.exit(f'GitHub API error: {data["errors"]}')
    cal = data['data']['user']['contributionsCollection']['contributionCalendar']
    total, weeks = cal['totalContributions'], cal['weeks']
    if not weeks:
        sys.exit('GitHub returned an empty calendar; keeping the previous pictures')
    os.makedirs(out, exist_ok=True)
    for theme in THEMES:
        for mobile in (0, 1):
            name = f'activity{"-mobile" if mobile else ""}-{theme}.svg'
            open(os.path.join(out, name), 'w').write(draw(weeks, total, theme, mobile))
    print(f'total={total} weeks={len(weeks)}')


if __name__ == '__main__':
    main()
