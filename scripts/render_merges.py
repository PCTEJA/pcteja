"""Synchronize public external merges, the profile index and both skyline themes."""

from collections import Counter, defaultdict
from datetime import date, datetime, timezone, timedelta
from html import escape
import json
import os
from pathlib import Path
import re
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from xml.etree import ElementTree

EXCLUDED_REPOS = {'cordon', 'spiderman_extension', 'spiderman-water-reminder-extension'}


def search(query, page):
    params = urlencode(dict(q=query, per_page=100, page=page, sort='created', order='asc'))
    request = Request('https://api.github.com/search/issues?' + params, headers={
        'Authorization': 'Bearer ' + os.environ['GITHUB_TOKEN'],
        'User-Agent': 'github-profile-skyline',
        'Accept': 'application/vnd.github+json',
    })
    with urlopen(request, timeout=25) as response:
        return json.load(response)


def query_for(user):
    return f'author:{user} is:pr is:merged is:public -user:{user}'


def public_merges(user):
    # Partition by merge date if the search API's 1,000-result cap is reached.
    def collect(start, end, split=False):
        query = query_for(user)
        if split:
            query += f' merged:{start}..{end}'
        found = {}
        for page in range(1, 11):
            result = search(query, page)
            if result['incomplete_results']:
                raise ValueError('Incomplete GitHub search')
            if page == 1:
                total = result['total_count']
                if total > 1000:
                    if start >= end:
                        raise ValueError('More than 1,000 merges on a single date')
                    mid = start + (end-start)//2
                    pair = collect(start, mid, True)
                    pair.update(collect(mid+timedelta(days=1), end, True))
                    if len(pair) != total:
                        raise ValueError('Search results changed during partitioning')
                    return pair
            if result['total_count'] != total:
                raise ValueError('Search results changed between pages')
            for pr in result['items']:
                repo = pr['repository_url'].split('/repos/')[-1]
                number = pr['number']
                when = pr['pull_request']['merged_at']
                if (not re.fullmatch(r'[A-Za-z0-9-]+/[A-Za-z0-9_.-]+', repo)
                        or repo.split('/')[0].lower() == user.lower()
                        or pr['user']['login'].lower() != user.lower()
                        or not isinstance(number, int) or number <= 0 or not when):
                    raise ValueError('Unexpected pull request in public results')
                found[repo, number] = when
            if len(found) == total:
                return found
            if len(result['items']) < 100:
                break
        raise ValueError('Missing or duplicate search results')

    result = collect(date(2008, 1, 1), datetime.now(timezone.utc).date())
    if not result:
        raise ValueError('Empty search response. Preserving previous profile.')
    # Filter only after verifying pagination against GitHub's unfiltered total.
    return {key: when for key, when in result.items()
            if key[0].split('/')[-1].casefold() not in EXCLUDED_REPOS}


# The first two districts follow GitHub organizations. The others group projects by use.
DISTRICTS = [
    ('Microsoft', '#397df2', '#86baff', '#2657bc'),
    ('Apache', '#ed8736', '#ffc589', '#b64a18'),
    ('AI & ML', '#0dac90', '#65e5cf', '#087669'),
    ('Dev tools', '#9360e8', '#c19cff', '#6b3aba'),
    ('Apps & SDKs', '#e65d80', '#ff9bb3', '#b32e5a'),
    ('Community', '#59829e', '#8abdda', '#355570'),
]
AI = {'jax-ml', 'nvidia', 'ray-project', 'vllm-project', 'headroomlabs-ai', 'cluely'}
TOOLS = {'astral-sh', 'morluto', 'npm'}
APPS = {'elevenlabs', 'python-ring-doorbell', 'getsentry', 'google-labs-code', 'filecoin-project'}
LABELS = {
    'microsoft/vscode-python-debugger': 'VS Code Python',
    'apache/iceberg-python': 'PyIceberg',
    'python-ring-doorbell/python-ring-doorbell': 'Ring Doorbell',
    'elevenlabs/packages': 'ElevenLabs',
    'getsentry/sentry-javascript': 'Sentry JS',
    'microsoft/typespec': 'TypeSpec',
    'google-labs-code/stitch-skills': 'Stitch skills',
    'morluto/rea': 'rea',
}


def district(repo):
    owner = repo.split('/')[0].lower()
    for index, owners in enumerate(({'microsoft'}, {'apache'}, AI, TOOLS, APPS)):
        if owner in owners:
            return index
    return 5


def skyline(counts, dark, latest, number):
    bg, end, ink, muted, line, lamp, garden = (
        ('#080e20', '#121d39', '#f2f6ff', '#adc0df', '#536990', '#fff4bc', '#1c805f') if dark else
        ('#ffffff', '#ecf2ff', '#121f3a', '#425372', '#afc5e4', '#fffde7', '#27946a'))
    buckets = [[] for _ in DISTRICTS]
    for repo, n in sorted(counts.items(), key=lambda item: (-item[1], item[0])):
        buckets[district(repo)].append((repo, n))
    # Keep the three main avenues stable. New repositories can extend onto more blocks.
    rows = []
    for groups, capacity in [((0, 1), 7), ((2, 3), 9), ((4, 5), 6)]:
        entries = [(i, repo, n) for i in groups for repo, n in buckets[i]]
        rows.append(entries[:capacity])
        for pos in range(capacity, len(entries), 9):
            rows.append(entries[pos:pos+9])
    height = 900 + 212*(len(rows)-3) + 44*max(0, len(rows[-1])-5)
    total = sum(counts.values())
    detail = ', '.join(f'{escape(k)}: {v}' for k, v in sorted(counts.items()))
    accent = '#ffcf55' if dark else '#b35600'
    parts = []
    add = parts.append
    add(f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1020" height="{height}" viewBox="0 0 1020 {height}" role="img" aria-labelledby="t d">
<title id="t">{total} merged pull requests across {len(counts)} repositories</title>
<desc id="d">{detail}</desc>
<style>
text{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif;fill:{ink}}}
.mono{{font-family:"SFMono-Regular",Consolas,"Liberation Mono",monospace;font-size:15px}}
.kicker{{font-size:14px;font-weight:700;letter-spacing:3px;fill:{muted}}}
.name{{font-size:18px;font-weight:500}}
.avenue{{font-size:12px;font-weight:bold;letter-spacing:2px;fill:white;text-anchor:middle}}
@media(max-width:560px){{.name{{font-size:21px}}.mono{{font-size:16px}}}}
@media(prefers-reduced-motion:no-preference){{
@keyframes rise{{from{{transform:scaleY(.05)}}to{{transform:scaleY(1)}}}}
.tower{{animation:rise 1.1s cubic-bezier(.17,.82,.32,1) backwards}}
@keyframes blink{{0%,100%{{opacity:.4}}50%{{opacity:1}}}}
.beacon{{animation:blink 3s ease-in-out infinite}}
@keyframes pulse{{to{{stroke-dashoffset:-260}}}}
.traffic{{animation:pulse 7s linear infinite}}
}}
</style>
<defs>
<linearGradient id="bg" x2=".45" y2="1"><stop stop-color="{bg}"/><stop offset="1" stop-color="{end}"/></linearGradient>
<pattern id="dots" width="42" height="42" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.15" fill="{line}" opacity=".45"/><circle cx="24" cy="24" r=".9" fill="{line}" opacity=".35"/></pattern>
<g id="tree">
<ellipse cx="4" cy="0" rx="8" ry="3" fill="#1b3552" opacity=".22"/>
<path d="M0 0v-14" stroke="#8d654b" stroke-width="2.7"/>
<ellipse cy="-15" rx="7" ry="9" fill="{garden}"/><ellipse cx="-2" cy="-17" rx="5" ry="6.5" fill="#6ed590"/>
</g>
<g id="light"><path d="M0 0v-19l5 -2" fill="none" stroke="{muted}" stroke-width="1.5"/><circle class="beacon" cx="5" cy="-21" r="3" fill="#ffb449"/></g>''')
    for i, (name, main, tint, deep) in enumerate(DISTRICTS):
        if not buckets[i]:
            continue
        window = lamp if dark else '#f0f7ff'
        add(f'''<g id="floor{i}">
<path d="M-22 -11L0 0V-19L-22 -30Z" fill="{main}"/>
<path d="M0 0L22 -11V-30L0 -19Z" fill="{deep}"/>
<path d="M-22 -11L0 0L22 -11" stroke="{tint}" stroke-width="1.4" fill="none"/>
<g transform="skewY(26.565)" fill="{window}"><rect x="-19" y="-14" width="6" height="9" opacity=".83"/><rect x="-10" y="-14" width="6" height="9" opacity=".51"/></g>
<g transform="skewY(-26.565)" fill="{window}"><rect x="4" y="-14" width="6" height="9" opacity=".45"/><rect x="13" y="-14" width="6" height="9" opacity=".78"/></g></g>
<g id="roof{i}"><path d="M-22 -11L0 -22 22 -11 0 0Z" stroke="{tint}" fill="{tint}"/><path d="M-17 -11L0 -19.5 17 -11 0 -2.5Z" stroke="{main}" fill="none" opacity=".58"/></g>''')
    add(f'''</defs>
<rect x="1" y="1" width="1018" height="{height-2}" rx="22" fill="url(#bg)" stroke="{line}" stroke-opacity=".6"/>
<rect x="2" y="2" width="1016" height="{height-4}" rx="22" fill="url(#dots)"/>
<text x="40" y="49" class="kicker">OPEN SOURCE SKYLINE</text>
<text x="38" y="102" font-size="41" font-weight="750" letter-spacing="-1.5">{total} merged PRs</text>
<text x="40" y="138" font-size="23" style="fill:{muted}">across {len(counts)} repositories</text>''')
    for i, bucket in enumerate(buckets):
        if not bucket:
            continue
        name, main, tint, deep = DISTRICTS[i]
        x, y = 40 + (i%2)*195, 181 + (i//2)*32
        add(f'<rect x="{x}" y="{y-13}" width="13" height="13" rx="3" fill="{main}"/>')
        add(f'<text x="{x+22}" y="{y}" class="name">{escape(name)} <tspan font-weight="bold" style="fill:{tint if dark else deep}">{sum(n for _, n in bucket)}</tspan></text>')

    add(f'''<g transform="translate(47 277)">
<circle r="6" fill="{accent}"/><circle class="beacon" r="10" fill="none" stroke="{accent}" stroke-width="1.5"/>
<text x="16" y="6" font-size="17" font-weight="600" style="fill:{accent}">Latest merge · #{number}</text></g>''')
    for row, entries in enumerate(rows):
        # The avenue rises by half its horizontal length. Coordinates start at its high end.
        x = 762 if row == 0 else 778
        y = (164 if row == 0 else 399+(row-1)*212)
        pitch = 80 if len(entries) > 8 else 86
        centers = []
        for j, (i, repo, n) in enumerate(entries):
            if j and entries[j-1][0] != i:
                x -= 16
                y += 8
            centers.append((x,y))
            x -= pitch
            y += pitch//2

        for j, (i, repo, n) in enumerate(entries):
            if j and entries[j-1][0] == i:
                continue
            size = sum(1 for item in entries[j:] if item[0] == i)
            name, main, tint, deep = DISTRICTS[i]
            x,y = centers[j]
            run = pitch*size
            road = '#253755' if dark else '#f8fbff'
            add(f'''<g transform="translate({x} {y})">
<path d="M0 -42l84 42 -{run} {run/2} -84 -42Z" transform="translate(0 25)" fill="#0a1435" opacity=".12"/>
<path d="M0 -42L84 0l-{run} {run/2} -84 -42Z" fill="{road}"/>
<path d="M0 -42L84 0l-{run} {run/2} -84 -42Z" fill="{main}" opacity=".14" stroke="{tint}"/>
<path d="M84 0l-{run} {run/2}v19l{run} -{run/2}Z" fill="{deep}"/>
<path d="M{84-run} {run/2}l-84 -42v19l84 42Z" fill="{main}"/>
<path d="M75 0l-{run-6} {(run-6)/2}" stroke="{main}" stroke-width="2.5" opacity=".62"/>
<path class="traffic" d="M75 0l-{run-6} {(run-6)/2}" stroke="{lamp}" stroke-width="2.5" stroke-dasharray="15 245"/>''')
            if size >= 2:
                add(f'<text class="avenue" transform="translate({84-run/2} {run/4+14}) skewY(-26.565)">{escape(name.upper())}</text>')
            add('</g>')

        for j, (i, repo, n) in enumerate(entries):
            x, y = centers[j]
            name, main, tint, deep = DISTRICTS[i]
            label = LABELS.get(repo, repo.split('/')[-1])
            if len(label) > 14:
                label = label[:13] + '…'
            add(f'<g transform="translate({x} {y})"><title>{escape(repo)} · {n}</title>')
            add('<path d="M-22 -11L0 -22 37 -4 15 7Z" fill="#16294b" opacity=".18"/>')
            add(f'<use xlink:href="#{"tree" if j%3!=1 else "light"}" x="36" y="-18"/>')
            limit = 115 if row == 0 or (row == 1 and j > 5) else 77
            scale = min(1, limit/(n*19))
            add(f'<g transform="scale(1 {scale:.4f})"><g class="tower" style="animation-delay:{(len(entries)-j)*.07:.2f}s">')
            for floor in range(n):
                add(f'<use xlink:href="#floor{i}" y="{-19*floor}"/>')
            add(f'<use xlink:href="#roof{i}" y="{-19*n}"/>')
            if n >= 2:
                add(f'''<g transform="translate(0 {-19*n-7})">
<path d="M-9 -4.5v-6L0 -6v6Z" fill="{main}"/><path d="M0 0v-6l9 -4.5v6Z" fill="{deep}"/>
<path d="M0 -6L-9 -10.5 0 -15 9 -10.5Z" fill="{tint}" stroke="{main}" stroke-width=".7"/></g>''')
            add('</g></g>')
            if repo == latest:
                # Keep the beacon round even as the tower grows.
                top = -(19*n + (22 if n >= 2 else 16))*scale
                add(f'''<g transform="translate(0 {top:.2f})">
<path d="M0 0V-11" stroke="{accent}" stroke-width="2"/>
<circle cy="-12" r="6.5" fill="#ffd34a" stroke="#a95100" stroke-width="2"/>
<circle class="beacon" cy="-12" r="11" fill="none" stroke="{accent}" stroke-width="2.5"/>
</g>''')
            add(f'''<path d="M42 40l13 7" fill="none" stroke="{main}" stroke-width="2"/>
<text class="mono" x="58" y="55"><tspan font-weight="bold" style="fill:{tint if dark else deep}">{n}</tspan> {escape(label)}</text></g>''')
    add(f'<text x="981" y="{height-27}" text-anchor="end" font-size="17" style="fill:{muted}">1 building per repo · 1 floor per merged PR</text></svg>')
    return '\n'.join(parts)+'\n'


def replace_section(text, key, body):
    start, end = (f'<!-- {key}:{boundary} -->' for boundary in ('start', 'end'))
    if text.count(start) != 1 or text.count(end) != 1 or text.index(start) > text.index(end):
        raise ValueError(f'Missing or ambiguous {key} markers')
    return text.split(start)[0] + start + '\n' + body.strip() + '\n' + end + text.split(end)[1]


def profile_text(text, user, merges):
    grouped = defaultdict(list)
    for repo, number in merges:
        grouped[repo].append(number)
    link = '#profile-merges'
    latest, num = max(merges, key=lambda key: (merges[key], key))
    stats = f'{len(merges)} merged pull requests across {len(grouped)} repositories'
    summary = f"""**[{stats}]({link})** · Latest merge [**{latest} #{num}**](https://github.com/{latest}/pull/{num})

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="profile/city-dark.svg">
  <img src="profile/city-light.svg" width="100%" alt="{stats}. One floor per merge. Latest merge in {latest}.">
</picture>"""
    index = ['<a name="profile-merges"></a>', '', '<details>', f'<summary><b>{stats}</b></summary>', '']
    for repo in sorted(grouped, key=str.lower):
        links = [f'[#{n}](https://github.com/{repo}/pull/{n})' for n in sorted(grouped[repo])]
        index.append('- ' + repo + ' · ' + ' · '.join(links))
    index.extend(['', '</details>'])
    text = replace_section(text, 'skyline', summary)
    return replace_section(text, 'merges', '\n'.join(index))


def render(user):
    merges = public_merges(user)
    latest, number = max(merges, key=lambda key: (merges[key], key))
    counts = Counter(repo for repo, _ in merges)
    readme = Path('README.md')
    outputs = {readme: profile_text(readme.read_text(encoding='utf-8'), user, merges)}
    for theme in ('light', 'dark'):
        svg = skyline(counts, theme == 'dark', latest, number)
        ElementTree.fromstring(svg)
        outputs[Path(f'profile/city-{theme}.svg')] = svg
    # Never touch a hand-written section or produce a timestamp-only commit.
    for path, content in outputs.items():
        if not path.exists() or path.read_text(encoding='utf-8') != content:
            path.write_text(content, encoding='utf-8')
    print(f'{len(merges)} public external merges in {len(counts)} repositories')


if __name__ == '__main__':
    render(os.environ.get('PROFILE_USER', 'PCTEJA'))
