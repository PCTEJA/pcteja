"""Synchronize public external merges, the profile index and the animated skyline."""

import json
import os
import re
from collections import Counter, defaultdict
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from xml.etree import ElementTree

from skyline import skyline, draw
from hashlib import sha256

EXCLUDED_REPOS = {"cordon", "spiderman_extension", "spiderman-water-reminder-extension"}


def search(query, page):
    params = urlencode(
        {"q": query, "per_page": 100, "page": page, "sort": "created", "order": "asc"}
    )
    request = Request(
        "https://api.github.com/search/issues?" + params,
        headers={
            "Authorization": "Bearer " + os.environ["GITHUB_TOKEN"],
            "User-Agent": "github-profile-skyline",
            "Accept": "application/vnd.github+json",
        },
    )
    with urlopen(request, timeout=25) as response:
        return json.load(response)


def query_for(user):
    return f"author:{user} is:pr is:merged is:public -user:{user}"


def public_merges(user):
    # Partition by merge date if the search API's 1,000-result cap is reached.
    def collect(start, end, split=False):
        query = query_for(user)
        if split:
            query += f" merged:{start}..{end}"
        found = {}
        for page in range(1, 11):
            result = search(query, page)
            if result["incomplete_results"]:
                raise ValueError("Incomplete GitHub search")
            if page == 1:
                total = result["total_count"]
                if total > 1000:
                    if start >= end:
                        raise ValueError("More than 1,000 merges on a single date")
                    mid = start + (end - start) // 2
                    pair = collect(start, mid, True)
                    pair.update(collect(mid + timedelta(days=1), end, True))
                    if len(pair) != total:
                        raise ValueError("Search results changed during partitioning")
                    return pair
            if result["total_count"] != total:
                raise ValueError("Search results changed between pages")
            for pr in result["items"]:
                repo = pr["repository_url"].split("/repos/")[-1]
                number = pr["number"]
                when = pr["pull_request"]["merged_at"]
                if (
                    not re.fullmatch(r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+", repo)
                    or repo.split("/")[0].lower() == user.lower()
                    or pr["user"]["login"].lower() != user.lower()
                    or not isinstance(number, int)
                    or number <= 0
                    or not when
                ):
                    raise ValueError("Unexpected pull request in public results")
                found[repo, number] = when
            if len(found) == total:
                return found
            if len(result["items"]) < 100:
                break
        raise ValueError("Missing or duplicate search results")

    result = collect(date(2008, 1, 1), datetime.now(UTC).date())
    if not result:
        raise ValueError("Empty search response. Preserving previous profile.")
    # Filter only after verifying pagination against GitHub's unfiltered total.
    return {
        key: when
        for key, when in result.items()
        if key[0].split("/")[-1].casefold() not in EXCLUDED_REPOS
    }


def replace_section(text, key, body):
    start, end = (f"<!-- {key}:{boundary} -->" for boundary in ("start", "end"))
    if (
        text.count(start) != 1
        or text.count(end) != 1
        or text.index(start) > text.index(end)
    ):
        raise ValueError(f"Missing or ambiguous {key} markers")
    return (
        text.split(start)[0]
        + start
        + "\n"
        + body.strip()
        + "\n"
        + end
        + text.split(end)[1]
    )


def profile_text(text, user, merges, version=None):
    version = version or str(len(merges))
    grouped = defaultdict(list)
    for repo, number in merges:
        grouped[repo].append(number)
    link = "#profile-merges"
    latest, num = max(merges, key=lambda key: (merges[key], key))
    stats = f"{len(merges)} merged pull requests across {len(grouped)} repositories"
    summary = f"""**[{stats}]({link})** · Latest merge [**{latest} #{num}**](https://github.com/{latest}/pull/{num})

<img src="profile/open-source-skyline.svg?v={version}" width="100%" alt="{stats}. One building per repository and one floor per merge. Latest merge in {latest}.">"""
    index = [
        '<a name="profile-merges"></a>',
        "",
        "<details>",
        f"<summary><b>{stats}</b></summary>",
        "",
    ]
    for repo in sorted(grouped, key=str.lower):
        links = [
            f"[#{n}](https://github.com/{repo}/pull/{n})" for n in sorted(grouped[repo])
        ]
        index.append("- " + repo + " · " + " · ".join(links))
    if PYTORCH_PR in merges:
        index.extend(["", "PyTorch #207131 was closed after its changes [landed on main](https://github.com/pytorch/pytorch/commit/3102ecfed49b1b9f91ff8b67704b5cbb00045d22)."])
    index.extend(["", "</details>"])
    text = replace_section(text, "skyline", summary)
    return replace_section(text, "merges", "\n".join(index))


PYTORCH_PR = ("pytorch/pytorch", 207131)


def include_landings(user, merges):
    # PyTorch's merge bot closed this PR with a separate commit on main.
    if user.casefold() == "pcteja":
        merges.setdefault(PYTORCH_PR, "2026-12-15T11:23:44Z")


def render(user):
    merges = public_merges(user)
    if not merges:
        raise ValueError("No eligible merges. Preserving previous profile.")
    include_landings(user, merges)
    latest, number = max(merges, key=lambda key: (merges[key], key))
    counts = Counter(repo for repo, _ in merges)
    readme = Path("README.md")

    svg = skyline(counts, latest, number)
    ElementTree.fromstring(svg)
    version = sha256(svg.encode()).hexdigest()[:12]
    outputs = {readme: profile_text(readme.read_text(encoding="utf-8"), user, merges, version)}
    for theme in ("light", "dark"):
        tree = draw(counts, latest, number, theme == "dark")
        outputs[Path(f"profile/city-{theme}.svg")] = ElementTree.tostring(tree, encoding="unicode") + "\n"
    outputs[Path("profile/open-source-skyline.svg")] = svg
    # Never touch a hand-written section or produce a timestamp-only commit.
    for path, content in outputs.items():
        if not path.exists() or path.read_text(encoding="utf-8") != content:
            path.write_text(content, encoding="utf-8")
    print(f"{len(merges)} public external merges in {len(counts)} repositories")


if __name__ == "__main__":
    render(os.environ.get("PROFILE_USER", "PCTEJA"))
