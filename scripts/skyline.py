"""Draw a self-contained, animated skyline with CSS light and dark themes."""

from html import escape
from xml.etree import ElementTree as ET

ET.register_namespace("", "http://www.w3.org/2000/svg")
# Local vector paths keep each scheduled refresh independent of third-party requests.
# Microsoft (Wikimedia Commons), Google (Devicon), NVIDIA (Simple Icons), Apache (ASF).
LOGOS = [
    (
        23,
        23,
        [
            ("#f35325", "M1 1h10v10H1z"),
            ("#81bc06", "M12 1h10v10H12z"),
            ("#05a6f0", "M1 12h10v10H1z"),
            ("#ffba08", "M12 12h10v10H12z"),
        ],
    ),
    (
        128,
        128,
        [
            (
                "#fff",
                "M44.59 4.21a63.28 63.28 0 004.33 120.9 67.6 67.6 0 0032.36.35 57.13 57.13 0 0025.9-13.46 57.44 57.44 0 0016-26.26 74.33 74.33 0 001.61-33.58H65.27v24.69h34.47a29.72 29.72 0 01-12.66 19.52 36.16 36.16 0 01-13.93 5.5 41.29 41.29 0 01-15.1 0A37.16 37.16 0 0144 95.74a39.3 39.3 0 01-14.5-19.42 38.31 38.31 0 010-24.63 39.25 39.25 0 019.18-14.91A37.17 37.17 0 0176.13 27a34.28 34.28 0 0113.64 8q5.83-5.8 11.64-11.63c2-2.09 4.18-4.08 6.15-6.22A61.22 61.22 0 0087.2 4.59a64 64 0 00-42.61-.38z",
            ),
            (
                "#e33629",
                "M44.59 4.21a64 64 0 0142.61.37 61.22 61.22 0 0120.35 12.62c-2 2.14-4.11 4.14-6.15 6.22Q95.58 29.23 89.77 35a34.28 34.28 0 00-13.64-8 37.17 37.17 0 00-37.46 9.74 39.25 39.25 0 00-9.18 14.91L8.76 35.6A63.53 63.53 0 0144.59 4.21z",
            ),
            (
                "#f8bd00",
                "M3.26 51.5a62.93 62.93 0 015.5-15.9l20.73 16.09a38.31 38.31 0 000 24.63q-10.36 8-20.73 16.08a63.33 63.33 0 01-5.5-40.9z",
            ),
            (
                "#587dbd",
                "M65.27 52.15h59.52a74.33 74.33 0 01-1.61 33.58 57.44 57.44 0 01-16 26.26c-6.69-5.22-13.41-10.4-20.1-15.62a29.72 29.72 0 0012.66-19.54H65.27c-.01-8.22 0-16.45 0-24.68z",
            ),
            (
                "#319f43",
                "M8.75 92.4q10.37-8 20.73-16.08A39.3 39.3 0 0044 95.74a37.16 37.16 0 0014.08 6.08 41.29 41.29 0 0015.1 0 36.16 36.16 0 0013.93-5.5c6.69 5.22 13.41 10.4 20.1 15.62a57.13 57.13 0 01-25.9 13.47 67.6 67.6 0 01-32.36-.35 63 63 0 01-23-11.59A63.73 63.73 0 018.75 92.4z",
            ),
        ],
    ),
    (
        24,
        24,
        [
            (
                "#76b900",
                "M8.948 8.798v-1.43a6.7 6.7 0 0 1 .424-.018c3.922-.124 6.493 3.374 6.493 3.374s-2.774 3.851-5.75 3.851c-.398 0-.787-.062-1.158-.185v-4.346c1.528.185 1.837.857 2.747 2.385l2.04-1.714s-1.492-1.952-4-1.952a6.016 6.016 0 0 0-.796.035m0-4.735v2.138l.424-.027c5.45-.185 9.01 4.47 9.01 4.47s-4.08 4.964-8.33 4.964c-.37 0-.733-.035-1.095-.097v1.325c.3.035.61.062.91.062 3.957 0 6.82-2.023 9.593-4.408.459.371 2.34 1.263 2.73 1.652-2.633 2.208-8.772 3.984-12.253 3.984-.335 0-.653-.018-.971-.053v1.864H24V4.063zm0 10.326v1.131c-3.657-.654-4.673-4.46-4.673-4.46s1.758-1.944 4.673-2.262v1.237H8.94c-1.528-.186-2.73 1.245-2.73 1.245s.68 2.412 2.739 3.11M2.456 10.9s2.164-3.197 6.5-3.533V6.201C4.153 6.59 0 10.653 0 10.653s2.35 6.802 8.948 7.42v-1.237c-4.84-.6-6.492-5.936-6.492-5.936z",
            )
        ],
    ),
    (
        800,
        1231,
        [
            (
                "#DD552C",
                "M340.565 490.125C371.984 412.419 407.04 334.865 444.655 266.127C388.506 224.415 334.59 134.468 312.439 94.616C304.483 103.656 299.318 114.069 296.976 122.539C276.107 197.903 350.394 288.909 290.56 255.659C240.706 227.952 128.448 167.276 85.6282 227.583C133.585 289.214 259.016 444.273 340.565 490.125Z",
            ),
            (
                "#F79A23",
                "M444.655 266.127C481.103 199.523 519.944 141.19 560.214 99.1643C560.214 99.1643 520.049 157.313 462.68 273.555C497.424 283.125 596.373 302.762 734.199 267.154C737.588 242.103 720.749 214.548 636.838 205.323C582.057 199.307 702.592 74.4897 615.272 15.4582C612.453 13.549 609.682 11.8645 606.967 10.3564C604.04 9.30555 600.948 8.34295 597.648 7.48463C495.667 -19.1313 481.532 153.824 440.837 116.644C375.076 56.5612 333.568 70.5992 312.439 94.616C334.59 134.468 388.506 224.415 444.655 266.127Z",
            ),
            (
                "#D22128",
                "M258.543 714.009C281.565 645.031 309.259 567.534 340.565 490.125C259.016 444.273 133.585 289.214 85.6282 227.583C77.0666 239.632 71.2159 256.437 69.267 279.419C58.8087 402.865 186.137 494.256 160.753 510.949C127.177 533.032 60.3486 457.902 34.0103 505.638C72.1864 554.691 149.95 643.322 258.543 714.009Z",
            ),
            (
                "#DD552C",
                "M611.342 447.778C546.872 424.78 678.712 363.101 721.523 297.669C727.001 289.302 732.663 278.489 734.199 267.154C596.373 302.762 497.424 283.125 462.68 273.555C432.982 333.742 398.687 409.587 362.922 501.034C400.171 516.965 552.266 575.812 767.094 576.117C803.213 482.023 672.528 469.597 611.342 447.778Z",
            ),
            (
                "#D22128",
                "M283.454 726.427C321.337 738.235 446.861 773.506 580.172 768.196C598.081 719.697 531.124 714.964 525.671 676.067C521.448 645.97 701.878 701.359 759.932 591.92C762.867 586.385 765.157 581.163 767.094 576.117C552.266 575.812 400.171 516.965 362.921 501.034C336.784 567.863 309.896 642.865 283.454 726.427Z",
            ),
            (
                "#7C297D",
                "M283.454 726.427C266.431 780.212 249.637 837.672 233.336 898.396C227.553 919.926 221.839 941.857 216.205 964.27C342.735 1006.05 459.248 964.366 463.198 912.706C463.23 912.297 463.154 911.992 463.178 911.599C466.189 856.883 384.195 887.213 386.136 854.317C388.085 821.179 529.284 854.124 572.95 783.076C576.298 777.629 578.48 772.792 580.172 768.196C446.861 773.506 321.337 738.235 283.454 726.427Z",
            ),
            (
                "#7C297D",
                "M34.0104 505.638C32.1657 508.983 30.5015 512.85 29.082 517.47C4.56029 597.182 177.956 704.263 154.365 727.606C133.1 748.639 105.386 700.573 71.2119 720.427C67.4665 722.609 63.6649 725.36 59.7631 729.363C21.1139 768.966 59.1576 883.058 168.813 943.959C143.225 1029.89 117.749 1125.91 92.8102 1226.31C101.857 1223.14 112.684 1219.97 115.379 1211.43C119.425 1194.8 144.432 1093.56 185.034 956.224C185.034 956.224 192.445 928.092 206.011 881.743C218.554 838.883 236.379 780.429 258.543 714.009C149.95 643.322 72.1864 554.691 34.0104 505.638Z",
            ),
        ],
    ),
]
AI = {"jax-ml", "ray-project", "vllm-project", "headroomlabs-ai", "cluely"}
TOOLS = {"astral-sh", "morluto", "npm"}
APPS = {"elevenlabs", "python-ring-doorbell", "getsentry", "filecoin-project"}
LABELS = {
    "microsoft/vscode-python-debugger": "VS Code Python",
    "apache/iceberg-python": "PyIceberg",
    "python-ring-doorbell/python-ring-doorbell": "Ring Doorbell",
    "elevenlabs/packages": "ElevenLabs",
    "getsentry/sentry-javascript": "Sentry JS",
    "microsoft/typespec": "TypeSpec",
    "google-labs-code/stitch-skills": "Stitch skills",
    "morluto/rea": "rea",
}


labels = {
    **LABELS,
    "googleapis/google-cloud-python": "Cloud Python",
    "google-labs-code/stitch-skills": "Stitch Skills",
    "apache/airflow": "Airflow",
    "apache/beam": "Beam",
    "apache/fineract": "Fineract",
    "jax-ml/jax": "JAX",
    "ray-project/ray": "Ray",
    "vllm-project/vllm": "vLLM",
    "astral-sh/ruff": "Ruff",
    "scipy/scipy": "SciPy",
    "headroomlabs-ai/headroom": "Headroom",
    "BerriAI/litellm": "LiteLLM",
    "dagster-io/dagster": "Dagster",
    "openclaw/openclaw": "OpenClaw",
    "hummingbot/hummingbot": "Hummingbot",
}
styles = """
@media(prefers-reduced-motion:no-preference){
.move{animation:var(--anim)}
@keyframes build{from{transform:translateY(var(--height))}to{transform:translateY(0)}}
@keyframes wind{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(4deg)}}
@keyframes pulse{0%,100%{opacity:.48}50%{opacity:1}}
@keyframes signal{0%,100%{opacity:0}10%{opacity:1}0%{transform:scale(.6)}85%,100%{transform:scale(1.65)}}
@keyframes shuttle{0%{transform:translate(0,0)}0%,78%,100%{opacity:0}6%,72%{opacity:1}78%,100%{transform:translate(169px,-84.5px)}}
@keyframes gleam{0%,24%,100%{opacity:0}0%{transform:translateY(var(--top))}12%{opacity:.45}24%,100%{transform:translateY(0)}}
}
"""
names = [
    "Microsoft",
    "Google",
    "NVIDIA",
    "Apache",
    "Dev tools",
    "AI & ML",
    "Apps & SDKs",
    "Community",
]


def district(repo):
    owner = repo.split("/")[0].casefold()
    for index, owners in enumerate(
        (
            {"microsoft"},
            {"google", "googleapis", "google-labs-code"},
            {"nvidia"},
            {"apache"},
            TOOLS,
            AI,
            APPS,
        )
    ):
        if owner in owners:
            return index
    return 7


def short(label, width):
    return label if len(label) <= width else label[: width - 1] + "…"


def draw(counts, latest, number, dark):
    # Sort independently of GitHub's page order, then split long streets into blocks.
    groups = [[] for _ in names]
    for repo, n in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0])):
        groups[district(repo)].append((repo, n))
    tot = [sum(n for _, n in group) for group in groups]
    blocks = []
    for i in (0, 3, 1, 2, 4, 5, 6, 7):
        for offset in range(0, len(groups[i]), 6):
            blocks.append((i, offset, groups[i][offset : offset + 6]))
    rows = (len(blocks) + 1) // 2
    H = 232 + 292 * rows
    total = sum(tot)
    detail = ", ".join(f"{repo}: {n}" for repo, n in sorted(counts.items()))
    white = "#fff"
    sans = "Segoe UI,Arial,sans-serif"
    mono = "Consolas,monospace"
    s = []
    a = s.append

    def f(n):
        return str(round(n, 2))

    def grad(id, colors, rad=False, horiz=False):
        tag = "radialGradient" if rad else "linearGradient"
        v = "" if rad else ('x2="1" y2="0"' if horiz else 'x2="0" y2="1"')
        a(f'<{tag} id="{id}" {v}>')
        for j, c in enumerate(colors):
            c, op = c if type(c) == tuple else (c, 1)
            a(
                f'<stop offset="{j / (len(colors) - 1):.3f}" stop-color="{c}" stop-opacity="{op}"/>'
            )
        a(f"</{tag}>")

    def url(k):
        return f"url(#{k})"

    def g(x=0, y=0, angle=0, z=1, o=1):
        a(
            f'<g transform="translate({f(x)} {f(y)}) rotate({f(angle)}) scale({z})" opacity="{o}">'
        )

    def end(n=1):
        a("</g>" * n)

    def mov(key, d=5, lag=0, ease="ease-in-out", loop="infinite", opt=""):
        a(
            f'<g class="move" style="--anim:{key} {f(d)}s {ease} {f(-lag)}s {loop} both;{opt}">'
        )

    def rect(x, y, w, h, c, b=0, o=1):
        a(
            f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{b}" fill="{c}" opacity="{f(o)}"/>'
        )

    def dot(x, y, r, c, o=1):
        a(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" opacity="{f(o)}"/>')

    def ell(x, y, w, h, c="none", line="none", lw=1, o=1, dash="none"):
        a(
            f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(w)}" ry="{f(h)}" fill="{c}" stroke="{line}" stroke-width="{lw}" stroke-dasharray="{dash}" opacity="{f(o)}"/>'
        )

    def ring(x, y, r, c, w=1, o=1, dash="none"):
        ell(x, y, r, r, "none", c, w, o, dash)

    def p(d, c="none", l="none", w=1, o=1, extra=""):
        a(
            f'<path d="{d}" fill="{c}" stroke="{l}" stroke-width="{w}" opacity="{f(o)}" {extra}/>'
        )

    def path(pts, c="none", l="none", w=1, o=1, close=False):
        p(
            "M" + " ".join(f"{f(x)},{f(y)}" for x, y in pts) + ("Z" if close else ""),
            c,
            l,
            w,
            o,
        )

    def line(x, y, X, Y, c, w=1, o=1):
        path([(x, y), (X, Y)], l=c, w=w, o=o)

    def t(x, y, txt, sz, c=white, w=400, anc="start", sp=0, font=sans):
        a(
            f'<text x="{f(x)}" y="{f(y)}" text-anchor="{anc}" font-family="{font}" font-size="{sz}" font-weight="{w}" fill="{c}" letter-spacing="{sp}">{escape(str(txt))}</text>'
        )

    def logo(i, x, y):
        w, h, paths = LOGOS[i]
        z = [49, 51, 59, 61][i] / max(w, h)
        g(x, y)
        rect(-34, -34, 68, 68, "#ffffff", 16)
        a(
            f'<g class="brand" transform="scale({z}) translate({-w / 2} {-h / 2})"><title>{names[i]}</title>'
        )
        for color, d in paths:
            p(d, color)
        end(2)

    def icon(i, x, y, c):
        g(x, y)
        a(
            f'<g fill="none" stroke="{c}" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.4">'
        )
        for d in [
            "M-8 -8L-16 0L-8 8M8 -8L16 0L8 8M3 -13L-3 13",
            "M-2 -15Q-1 -3 11 -1Q-1 1 -2 14Q-4 2 -15 -1Q-4 -2 -2 -15ZM11 -15V-7M7 -11H15M11 6V12M8 9H14",
            "M0 -14L16 -6L0 2L-16 -6ZM-16 1L0 9L16 1M-16 8L0 16L16 8",
            "M-6 2a6 6 0 1 0 0 -12a6 6 0 1 0 0 12M-16 13Q-16 5 -6 5Q4 5 4 13M5 -10Q15 -6 6 1M9 5Q16 6 16 13",
        ][i : i + 1]:
            a(f'<path d="{d}"/>')
        end(2)

    def tree(x, y, q):
        g(x, y, 0, q)
        ell(2, 1, 9, 3, "#0d2944", o=0.22)
        rect(-1.5, -13, 3, 14, "#996241", 1)
        mov("wind", 4.2, x * 0.12)
        ell(0, -18, 8.5, 12, leaf)
        ell(-2.5, -21, 5.5, 8, sprout)
        p("M-5 -22L0 -16L5 -24M0 -16V-9", l="#196e54", w=1.1, o=0.6)
        end(2)

    def lamp(x, y):
        g(x, y)
        ell(0, 0, 4, 2, "#38486a")
        p("M0 0V-25l6 -3", l=post, w=2)
        mov("pulse", 3.5, x)
        dot(6, -28, 10, "#ffce65", 0.19)
        dot(6, -28, 3.5, "#ffca48")
        end(2)

    def beacon(x, y):
        g(x, y)
        mov("signal", 2.7)
        ring(0, 0, 9, amber, 1.5)
        end()
        dot(0, 0, 7, amber)
        dot(0, 0, 3.3, "#ffedaf")
        end()

    def block(x, y, n, scale, repo, lag):
        g(x, y, 0, scale)
        a(f'<g class="building"><title>{escape(repo)} · {n} merged PRs</title>')
        p("M-19 0L0 -10L38 1L16 12Z", "#0c233e", o=0.2)
        height = min(
            (87 if repo == latest else 107) / scale
            if scale > 1
            else (95 if repo == latest else 109) / scale,
            18 * n,
        )
        step = height / n
        a('<g clip-path="url(#footprint)">')
        mov(
            "build",
            1.08 + height * 0.002,
            -lag,
            "cubic-bezier(.18,.68,.25,1)",
            "1",
            f"--height:{height}px",
        )
        # Split the facade into two skewed planes. Window rows are one-to-one with PRs.
        for side in [0, 1]:
            a(
                f'<g transform="translate(0 10) skewY({26.565 if side == 0 else -26.565})">'
            )
            X = -20 if not side else 0
            rect(X, -height, 20, height, main if not side else deep)
            for j in range(n):
                Y = -(j + 1) * step
                if not side:
                    a('<g class="floor">')
                rect(
                    X, Y, 20, min(1.65, 0.21 * step), tint, 0, 0.8 if not side else 0.46
                )
                for k in (0, 1):
                    lit = (j * 3 + k * 5 + side + len(repo)) % 7
                    color = (
                        ("#ffebad" if lit <= 2 else "#9de9ff") if dark else "#f6fdff"
                    )
                    rect(
                        X + 3 + k * 8,
                        Y + step * 0.25,
                        5.6,
                        step * 0.55,
                        color,
                        0.35,
                        [0.9, 0.76, 0.85, 0.39, 0.54, 0.68, 0.86][lit],
                    )
                if not side:
                    end()
            mov("gleam", 10, -lag * 3, opt=f"--top:{18 - height}px")
            rect(X, -18, 20, 18, "url(#shine)", 0, 0.53)
            end(2)
        g(0, -height)
        p("M-20 0L0 -10L20 0L0 10Z", tint)
        p("M-16 0L0 -8L16 0L0 8Z", "none", main, 1.3, 0.75)
        if n > 1:
            p("M-9 0V-6L0 -1.5V4.5Z", main)
            p("M0 4.5V-1.5L9 -6V0Z", deep)
            p("M-9 -6L0 -10.5L9 -6L0 -1.5Z", tint)
        if repo == latest:
            line(0, -7, 0, -23, post, 2.5)
            beacon(0, -23)
        end(5)

    def street(i, G, row):
        # Parallel avenues follow the 2:1 isometric grid.
        g(218, 198)
        base = "M-3 0L191 -97L279 -53L85 44Z"
        g(1, 18)
        p(base, "#101a35", o=0.16)
        end()
        p("M-3 0L85 44V57L-3 13Z", main)
        p("M85 44L279 -53V-40L85 57Z", deep)
        p(base, pavement)
        p(base, main, o=0.19)
        p("M3 0L191 -94L273 -53L85 41Z", "none", tint, 1.3, 0.86)
        p("M14 1L192 -88L233 -67L55 22Z", main, o=0.16)
        p("M75 31L257 -60", l=road, w=12)
        p("M75 31L257 -60", l=roadline, w=1.4, o=0.83, extra='stroke-dasharray="6 5"')
        for off in (0, 157):
            for j in range(3):
                x = 83 + off + j * 3.6
                y = 31 - (x - 75) * 0.5
                line(x - 4, y - 2, x + 4, y + 2, white, 1.6, 0.93)
        g(82, 27)
        mov("shuttle", 8.8, 2.1 * row + 1.24 * i, "linear")
        p("M-10 1L2 7L15 0L4 -5Z", "#08152b", o=0.28)
        p("M-10 0V-5L-3 -2V3Z", main)
        p("M-3 3V-2L10 -8V-3Z", deep)
        p("M-10 -5L3 -11.5L10 -8L-3 -1.5Z", "#f8faff")
        p("M-6 -6L2 -10L7 -7.5L-1 -3.5Z", "#55759b")
        dot(-7, 0, 1.1, "#ff804c")
        dot(9, -4, 1, "#fff497")
        end(2)
        k = len(G)
        if k >= 3:
            for x in (
                [27, 86, 147]
                if k == 3
                else [25, 72, 119, 166]
                if k == 4
                else [20, 58, 96, 134, 172]
            ):
                tree(x, -x / 2 + 5, 0.8)
        else:
            for x in [27, 48, 97, 178] if k == 1 else [28, 105, 177]:
                tree(x, -x / 2 + 5, 0.95)
        positions = {
            1: [134],
            2: [144, 65],
            3: [166, 105, 44],
            4: [178, 131, 84, 37],
            5: [184, 146, 108, 70, 32],
            6: [187, 155, 123, 91, 59, 27],
        }[k]
        if k == 1:
            g(74, -23)
            ell(0, 0, 30, 15, deep)
            ell(0, -3, 30, 15, "#fbfbff")
            ell(0, -3, 25, 11, "#39acd1")
            ell(0, -3, 19, 8, "#85ebef")
            mov("pulse", 2.2)
            ell(0, -3, 13, 5, "none", white, 1.6)
            p("M-12 -4Q-7 -25 0 -4Q7 -25 12 -4M0 -4V-26", l="#e5ffff", w=2.2)
            end(2)
        for j, (repo, n) in enumerate(G):
            dx = positions[j]
            sc = {1: 1.24, 2: 1.14, 3: 1.08, 4: 0.99, 5: 0.85, 6: 0.71}[k]
            block(dx + 10, 6 - dx * 0.5, n, sc, repo, 0.16 * min(row, 5) + 0.1 * j)
        for x in [73, 159]:
            tree(x, 49 - x / 2, 0.75)
        lamp(219, -60)
        if k == 2:
            lamp(117, -10)
        end()

    ink, muted, bg, edge, post, amber, road, pavement, roadline, leaf, sprout = (
        [
            "#f0f5ff",
            "#aebeda",
            "#0d1628",
            "#31415a",
            "#b2c3e4",
            "#ffb453",
            "#26344c",
            "#334864",
            "#859ab7",
            "#23816b",
            "#5cd9a1",
        ]
        if dark
        else [
            "#10233e",
            "#4d6281",
            "#f9fbff",
            "#d7e2f1",
            "#586d88",
            "#eb7411",
            "#91a7bf",
            "#ffffff",
            "#f5fbff",
            "#228a66",
            "#6cd695",
        ]
    )
    s.clear()
    a(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="{H}" viewBox="0 0 1080 {H}" role="img" aria-labelledby="title desc"><title id="title">Open source skyline · {total} merged PRs in {len(counts)} repositories</title><desc id="desc">{escape(detail)}</desc>'
    )
    a(
        "<!-- Logo sources: Microsoft via Wikimedia Commons, Google via Devicon, NVIDIA via Simple Icons, Apache via apache.org/images/oakleaf.svg -->"
    )
    a(
        "<style>"
        + styles
        + '</style><defs><clipPath id="footprint"><path d="M-20 0L0 10L20 0V-220H-20Z"/></clipPath>'
    )
    grad("shine", [(white, 0), (white, 0.9), (white, 0)])
    a(
        f'<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="5" cy="5" r="1.2" fill="{muted}" opacity=".2"/></pattern></defs>'
    )
    rect(0, 0, 1080, H, bg, 28)
    a(
        f'<rect x="1" y="1" width="1078" height="{H - 2}" rx="27" fill="none" stroke="{edge}" stroke-width="2"/>'
    )
    t(40, 49, "OPEN SOURCE SKYLINE", 18, muted, 700, sp=2.6, font=mono)
    t(
        38,
        116,
        f"{total} merged PRs",
        52 if total < 100 else 48 if total < 1000 else 44,
        ink,
        700,
        sp=-1.9,
    )
    t(414, 114, f"across {len(counts)} repositories", 24, muted, 400)
    beacon(883, 45)
    t(1039, 51, "LATEST MERGE", 17, muted, 700, "end", 2, mono)
    t(
        1039,
        105,
        short(latest, 18) + "  #" + str(number),
        23 if len(latest) + len(str(number)) < 19 else 18,
        ink,
        600,
        "end",
    )
    line(40, 151, 1040, 151, edge, 1.6)
    line(540, 176, 540, H - 101, edge, 1.3)
    for row in range(rows):
        if row:
            line(40, 151 + row * 292, 1040, 151 + row * 292, edge, 1.3)
    for order, (i, offset, entries) in enumerate(blocks):
        main = [
            "#4389ff",
            "#efa622",
            "#7eb633",
            "#f58b3f",
            "#9e71f6",
            "#12b89e",
            "#ef638c",
            "#568cb9",
        ][i]
        deep = [
            "#2358be",
            "#ad6207",
            "#416f12",
            "#b94a16",
            "#6235b4",
            "#007868",
            "#b32959",
            "#305476",
        ][i]
        tint = [
            "#99c6ff",
            "#ffde84",
            "#c3eb83",
            "#ffbf8a",
            "#cbb2ff",
            "#7febd7",
            "#ffb0cc",
            "#a1cce8",
        ][i]
        accent = tint if dark else deep
        row = order // 2
        g(32 + 524 * (order % 2), 175 + row * 292)
        rect(223, 0, 275, 254, url("dots"))
        street(i, entries, row)
        if i < 4:
            rect(0, -8, 72, 72, edge, 18)
            logo(i, 36, 28)
        else:
            rect(2, 1, 54, 54, edge, 15)
            rect(4, 3, 50, 50, bg, 13)
            rect(4, 3, 50, 50, main, 13, 0.12)
            icon(i - 4, 29, 28, accent)
        t(86 if i < 4 else 70, 25, names[i], 27, ink, 700, sp=-0.6)
        t(
            87 if i < 4 else 71,
            53,
            (f"{tot[i]} PRs" if not offset else "Continued"),
            21,
            accent,
            650,
        )
        for j, (repo, n) in enumerate(entries):
            title = labels.get(repo, repo.split("/")[-1])
            y = 94 + 30 * j
            t(5, y, short(title, 15), 20.5 if len(title) < 15 else 17, ink, 400)
            t(213, y, n, 21, accent, 700, "end", font=mono)
            if repo == latest:
                beacon(62 if len(title) <= 3 else 232, y - 7)
        end()
    line(40, H - 81, 1040, H - 81, edge, 1.5)
    t(40, H - 32, "PCTEJA", 20, ink, 700, sp=2.2, font=mono)
    t(
        1038,
        H - 32,
        "One building per repository   ·   One floor per merged PR",
        20,
        muted,
        500,
        "end",
    )
    a("</svg>")
    st = "\n".join(s)
    return ET.fromstring(st)


def skyline(counts, latest, number):
    """Keep geometry shared and emit only the palette differences in the dark rule."""
    light, dark = [draw(counts, latest, number, mode) for mode in (False, True)]
    css = {}
    for d, l in zip(dark.iter(), light.iter(), strict=True):
        if d.tag != l.tag:
            raise ValueError("Theme geometry differs")
        rules = []
        for k, v in d.attrib.items():
            if v != l.get(k):
                if k not in ("stroke", "fill", "stop-color", "opacity", "stop-opacity"):
                    raise ValueError("Theme mismatch: " + k)
                rules.append(f"{k}:{v}")
        if rules:
            rule = ";".join(rules)
            name = css.setdefault(rule, "v" + str(len(css)))
            l.set("class", (l.get("class", "") + " " + name).strip())
    light.find("{*}style").text += (
        "\n@media (prefers-color-scheme:dark){"
        + "".join("." + key + "{" + rule + "}" for rule, key in css.items())
        + "}\n"
    )
    st = ET.tostring(light, encoding="unicode")
    st = st.replace(
        "<style>",
        "<!-- Marks: Microsoft via Wikimedia Commons, Google via Devicon, NVIDIA via Simple Icons, Apache Software Foundation via apache.org/images/oakleaf.svg -->\n<style>",
    )
    if st.count('class="building"') != len(counts) or st.count('class="floor"') != sum(
        counts.values()
    ):
        raise ValueError("Incomplete skyline")
    return st + "\n"
