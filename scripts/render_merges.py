"""Render a skyline of public merged PRs outside the profile owner's repositories."""

from collections import Counter
from html import escape
import json
import os
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen


def merged_counts(user):
    query = f'author:{user} is:pr is:merged is:public -user:{user}'
    seen = set()
    counts = Counter()
    for page in range(1, 11):
        params = urlencode(dict(q=query, per_page=100, page=page, sort='created', order='asc'))
        request = Request('https://api.github.com/search/issues?' + params, headers={
            'Authorization': 'Bearer ' + os.environ['GITHUB_TOKEN'],
            'User-Agent': 'github-profile-skyline',
            'Accept': 'application/vnd.github+json',
        })
        with urlopen(request, timeout=25) as response:
            data = json.load(response)
        if data['incomplete_results'] or data['total_count'] > 1000:
            raise ValueError('Incomplete GitHub search. Keep the previous skyline.')
        for pr in data['items']:
            repo = pr['repository_url'].split('/repos/')[1]
            key = repo, pr['number']
            if pr['pull_request']['merged_at'] and key not in seen:
                counts[repo] += 1
                seen.add(key)
        if len(seen) == data['total_count'] and seen:
            return counts
        if len(data['items']) < 100:
            break
    raise ValueError('Missing merges. Keep the previous skyline.')


def skyline(counts, dark):
    bg, ink, muted, grid = (('#0a1423', '#f4f8ff', '#adc0d6', '#233750') if dark else
                            ('#f0f6fc', '#0c213a', '#3b526e', '#d3e0ec'))
    groups = [
        ('Microsoft', '#5ce7d4' if dark else '#006b62', '#79f3de', '#169f9c', '#0c606e'),
        ('Apache', '#ffcc88' if dark else '#9a4906', '#ffdb98', '#ee9844', '#b35321'),
        ('Other projects', '#bdb4ff' if dark else '#5741a9', '#c7bfff', '#8974e2', '#51449d'),
    ]
    buckets = [[], [], []]
    for repo, count in sorted(counts.items()):
        owner = repo.split('/')[0].lower()
        index = {'microsoft': 0, 'apache': 1}.get(owner, 2)
        buckets[index].append((repo, count))

    total = sum(counts.values())
    title = f'{total} merged pull requests across {len(counts)} external repositories'
    detail = ', '.join(f'{escape(repo)}: {n}' for repo, n in sorted(counts.items()))
    svg = [f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1080" height="370" viewBox="0 0 1080 370" role="img" aria-labelledby="title desc">
<title id="title">{title}</title><desc id="desc">{detail}</desc>
<style>
text{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif}}
.head{{font-size:32px;font-weight:700;letter-spacing:-.6px}}
.legend{{font-size:22px;font-weight:600}}
@media(max-width:560px){{.head{{font-size:42px}}.legend{{font-size:28px}}}}
@media(prefers-reduced-motion:no-preference){{
@keyframes rise{{from{{transform:scaleY(.02)}}to{{transform:scaleY(1)}}}}
.tower{{animation:rise .7s cubic-bezier(.2,.8,.3,1) backwards}}
}}
</style>
<rect width="1080" height="370" rx="24" fill="{bg}"/>
<text x="40" y="56" class="head" fill="{ink}">{total} merged pull requests <tspan fill="{muted}"> / </tspan> {len(counts)} repositories</text>''']
    for y in range(106, 280, 36):
        svg.append(f'<path d="M40 {y}H1040" stroke="{grid}" stroke-dasharray="3 6"/>')

    # Reserve enough space for the labels as the repository count grows.
    weights = [len(b)**.75 for b in buckets]
    widths = [minimum + 304*w/sum(weights) for minimum, w in zip((230, 186, 250), weights)]
    left = 36
    step = 170 / max(counts.values())
    for i, ((label, color, roof, front, side), bucket, width) in enumerate(zip(groups, buckets, widths)):
        svg.append(f'''<defs>
<g id="level{i}">
<path fill="{front}" d="M-20 -8L0 0V-27L-20 -35Z"/>
<path fill="{side}" d="M20 -8L0 0V-27L20 -35Z"/>
<path fill="none" stroke="{roof}" stroke-width="1.5" d="M-20 -8L0 0 20 -8"/>
<path fill="none" stroke="{bg}" opacity=".5" stroke-width="10" stroke-dasharray="3 2" d="M-18 -21L-1 -14 18 -21"/>
<path fill="none" stroke="{roof}" stroke-width="6" stroke-dasharray="3 12" d="M-18 -21L-1 -14 18 -21"/>
</g>
<g id="cap{i}">
<path fill="{roof}" d="M-20 -8L0 -16 20 -8 0 0Z"/>
<path fill="{front}" d="M-11 -8L0 -12 11 -8 0 -4Z"/>
</g></defs>''')
        center = left + width/2
        n = sum(value for _, value in bucket)
        svg.append(f'<text class="legend" text-anchor="middle" x="{center:.1f}" y="339" fill="{color}">{label} · {n}</text>')
        svg.append(f'<path d="M{left:.1f} 302h{width:.1f}" stroke="{color}" stroke-width="2.5" opacity=".65"/>')
        # Keep the tallest towers near the middle of each district.
        ranked = sorted(bucket, key=lambda item: -item[1])
        ordered = ranked[1::2][::-1] + ranked[::2]
        pitch = min(65, width/max(1, len(bucket)))
        sx = min(1.38, pitch/45)
        for j, (repo, count) in enumerate(ordered):
            x = center + (j - (len(bucket)-1)/2)*pitch
            svg.append(f'<g transform="translate({x:.1f} 288) scale({sx:.3f} {step/27:.4f})"><title>{escape(repo)} · {count}</title>')
            svg.append(f'<g class="tower" style="animation-delay:{x/2500:.3f}s">')
            for level in range(count):
                svg.append(f'<use xlink:href="#level{i}" y="{-27*level}"/>')
            svg.append(f'<use xlink:href="#cap{i}" y="{-27*count}"/></g></g>')
        left += width + 21
    svg.append('</svg>')
    return '\n'.join(svg) + '\n'


def render(user):
    counts = merged_counts(user)
    for theme in ('light', 'dark'):
        Path(f'profile/merges-{theme}.svg').write_text(skyline(counts, theme == 'dark'), encoding='utf-8')


if __name__ == '__main__':
    render(os.environ.get('PROFILE_USER', 'PCTEJA'))
