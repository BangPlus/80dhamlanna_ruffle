from __future__ import annotations

import html
import json
import shutil
from pathlib import Path


SITE_TITLE_TH = "\u0e2d\u0e31\u0e01\u0e29\u0e23\u0e18\u0e23\u0e23\u0e21\u0e25\u0e49\u0e32\u0e19\u0e19\u0e32"
SITE_TITLE_EN = "Lanna Dhamma Script Learning Archive"
SITE_DESCRIPTION = (
    "This archive preserves the original Flash-based Lanna Dhamma script lessons "
    "and plays them in modern browsers using Ruffle."
)
SOURCE_SWF_FOLDER = "\u0e2d\u0e31\u0e01\u0e29\u0e23\u0e18\u0e23\u0e23\u0e21"

LESSONS = [
    {
        "slug": "00-introdhamlanna",
        "sourceSwf": "00 introdhamlanna.swf",
        "safeSwf": "00-introdhamlanna.swf",
        "thaiTitle": "\u0e1a\u0e17\u0e19\u0e33\u0e2d\u0e31\u0e01\u0e29\u0e23\u0e18\u0e23\u0e23\u0e21\u0e25\u0e49\u0e32\u0e19\u0e19\u0e32",
        "englishTitle": "Introduction to Lanna Dhamma Script",
        "summary": "\u0e1a\u0e17\u0e19\u0e33\u0e2a\u0e39\u0e48\u0e04\u0e38\u0e13\u0e04\u0e48\u0e32\u0e41\u0e25\u0e30\u0e20\u0e39\u0e21\u0e34\u0e1b\u0e31\u0e0d\u0e0d\u0e32\u0e02\u0e2d\u0e07\u0e2d\u0e31\u0e01\u0e29\u0e23\u0e18\u0e23\u0e23\u0e21\u0e25\u0e49\u0e32\u0e19\u0e19\u0e32",
    },
    {
        "slug": "01-lannaalphabet",
        "sourceSwf": "01 lannaalphabet.swf",
        "safeSwf": "01-lannaalphabet.swf",
        "thaiTitle": "\u0e1e\u0e22\u0e31\u0e0d\u0e0a\u0e19\u0e30\u0e25\u0e49\u0e32\u0e19\u0e19\u0e32",
        "englishTitle": "Lanna Alphabet",
        "summary": "\u0e40\u0e23\u0e35\u0e22\u0e19\u0e23\u0e39\u0e49\u0e1e\u0e22\u0e31\u0e0d\u0e0a\u0e19\u0e30\u0e1e\u0e37\u0e49\u0e19\u0e10\u0e32\u0e19\u0e02\u0e2d\u0e07\u0e2d\u0e31\u0e01\u0e29\u0e23\u0e18\u0e23\u0e23\u0e21\u0e25\u0e49\u0e32\u0e19\u0e19\u0e32",
    },
    {
        "slug": "02-lannasakod",
        "sourceSwf": "02 lannasakod.swf",
        "safeSwf": "02-lannasakod.swf",
        "thaiTitle": "\u0e15\u0e31\u0e27\u0e2a\u0e30\u0e01\u0e14\u0e25\u0e49\u0e32\u0e19\u0e19\u0e32",
        "englishTitle": "Lanna Final Consonants",
        "summary": "\u0e28\u0e36\u0e01\u0e29\u0e32\u0e23\u0e39\u0e1b\u0e41\u0e1a\u0e1a\u0e15\u0e31\u0e27\u0e2a\u0e30\u0e01\u0e14\u0e41\u0e25\u0e30\u0e01\u0e32\u0e23\u0e1b\u0e23\u0e30\u0e01\u0e2d\u0e1a\u0e04\u0e33",
    },
    {
        "slug": "03-lannasara",
        "sourceSwf": "03 lannasara.swf",
        "safeSwf": "03-lannasara.swf",
        "thaiTitle": "\u0e2a\u0e23\u0e30\u0e25\u0e49\u0e32\u0e19\u0e19\u0e32",
        "englishTitle": "Lanna Vowels",
        "summary": "\u0e40\u0e23\u0e35\u0e22\u0e19\u0e23\u0e39\u0e49\u0e2a\u0e23\u0e30\u0e41\u0e25\u0e30\u0e01\u0e32\u0e23\u0e1b\u0e23\u0e30\u0e2a\u0e21\u0e40\u0e2a\u0e35\u0e22\u0e07\u0e43\u0e19\u0e2d\u0e31\u0e01\u0e29\u0e23\u0e18\u0e23\u0e23\u0e21\u0e25\u0e49\u0e32\u0e19\u0e19\u0e32",
    },
    {
        "slug": "04-lannasign",
        "sourceSwf": "04 lannasign.swf",
        "safeSwf": "04-lannasign.swf",
        "thaiTitle": "\u0e40\u0e04\u0e23\u0e37\u0e48\u0e2d\u0e07\u0e2b\u0e21\u0e32\u0e22\u0e25\u0e49\u0e32\u0e19\u0e19\u0e32",
        "englishTitle": "Lanna Signs",
        "summary": "\u0e17\u0e33\u0e04\u0e27\u0e32\u0e21\u0e23\u0e39\u0e49\u0e08\u0e31\u0e01\u0e40\u0e04\u0e23\u0e37\u0e48\u0e2d\u0e07\u0e2b\u0e21\u0e32\u0e22\u0e1b\u0e23\u0e30\u0e01\u0e2d\u0e1a\u0e01\u0e32\u0e23\u0e40\u0e02\u0e35\u0e22\u0e19\u0e41\u0e25\u0e30\u0e01\u0e32\u0e23\u0e2d\u0e48\u0e32\u0e19",
    },
    {
        "slug": "05-lannanumeric",
        "sourceSwf": "05 lannanumeric.swf",
        "safeSwf": "05-lannanumeric.swf",
        "thaiTitle": "\u0e15\u0e31\u0e27\u0e40\u0e25\u0e02\u0e25\u0e49\u0e32\u0e19\u0e19\u0e32",
        "englishTitle": "Lanna Numerals",
        "summary": "\u0e40\u0e23\u0e35\u0e22\u0e19\u0e23\u0e39\u0e49\u0e15\u0e31\u0e27\u0e40\u0e25\u0e02\u0e25\u0e49\u0e32\u0e19\u0e19\u0e32\u0e41\u0e25\u0e30\u0e01\u0e32\u0e23\u0e43\u0e0a\u0e49\u0e07\u0e32\u0e19",
    },
    {
        "slug": "06-thanks",
        "sourceSwf": "06 thanks.swf",
        "safeSwf": "06-thanks.swf",
        "thaiTitle": "\u0e02\u0e2d\u0e1a\u0e04\u0e38\u0e13",
        "englishTitle": "Thanks",
        "summary": "\u0e2b\u0e19\u0e49\u0e32\u0e1b\u0e34\u0e14\u0e17\u0e49\u0e32\u0e22\u0e1a\u0e17\u0e40\u0e23\u0e35\u0e22\u0e19\u0e41\u0e25\u0e30\u0e04\u0e33\u0e02\u0e2d\u0e1a\u0e04\u0e38\u0e13",
    },
]


def roots() -> tuple[Path, Path]:
    output_root = Path(__file__).resolve().parents[1]
    project_root = output_root.parent
    source_root = project_root / "80dhamlanna" / "Webflash" / SOURCE_SWF_FOLDER
    return source_root, output_root


def ensure(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def copy_swfs(source_root: Path, output_root: Path) -> list[str]:
    swf_output = output_root / "assets" / "swf"
    ensure(swf_output)
    warnings: list[str] = []
    for lesson in LESSONS:
        source = source_root / lesson["sourceSwf"]
        destination = swf_output / lesson["safeSwf"]
        if not source.exists():
            warning = f"Missing SWF: {source}"
            warnings.append(warning)
            print(f"WARNING: {warning}")
            continue
        shutil.copy2(source, destination)
        print(f"Copied {source.name} -> {destination.relative_to(output_root)}")
    return warnings


def meta_tags(title: str, description: str) -> str:
    safe_title = html.escape(title)
    safe_description = html.escape(description)
    return f"""  <meta name="description" content="{safe_description}">
  <meta property="og:title" content="{safe_title}">
  <meta property="og:description" content="{safe_description}">
  <meta property="og:type" content="website">
  <meta name="twitter:card" content="summary">"""


def lesson_link(index: int, label: str) -> str:
    if 0 <= index < len(LESSONS):
        lesson = LESSONS[index]
        return f'<a class="button-link secondary" href="{html.escape(lesson["slug"])}.html">{label}</a>'
    return f'<span class="button-link secondary disabled" aria-disabled="true">{label}</span>'


def render_lesson_page(lesson: dict, index: int) -> str:
    title = f"{lesson['thaiTitle']} - {lesson['englishTitle']}"
    description = f"{lesson['summary']} | {lesson['englishTitle']} preserved from the original Flash lesson with Ruffle."
    swf_path = f"../assets/swf/{lesson['safeSwf']}"
    return f"""<!doctype html>
<html lang="th">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
{meta_tags(title, description)}
  <link rel="stylesheet" href="../assets/css/lanna-ruffle.css">
  <script src="https://unpkg.com/@ruffle-rs/ruffle"></script>
</head>
<body class="lesson-page">
  <header class="lesson-header">
    <div class="title-block">
      <a class="archive-mark" href="../index.html">{html.escape(SITE_TITLE_TH)}</a>
      <p class="eyebrow">Flash Lesson Preservation</p>
      <h1>{html.escape(lesson['thaiTitle'])}</h1>
      <p class="english-title">{html.escape(lesson['englishTitle'])}</p>
      <p class="lesson-summary">{html.escape(lesson['summary'])}</p>
    </div>
    <nav class="page-nav" aria-label="Lesson navigation">
      <a class="button-link" href="../index.html">Back to Archive</a>
      {lesson_link(index - 1, "Previous")}
      {lesson_link(index + 1, "Next")}
    </nav>
  </header>

  <main class="stage-shell">
    <section class="stage-card" aria-label="Flash lesson player">
      <div id="ruffle-stage" class="ruffle-stage" data-swf="{html.escape(swf_path)}">
        <p class="loading-message">Loading preserved Flash lesson...</p>
      </div>
      <noscript>
        <p class="error-message">JavaScript is required to play this preserved Flash lesson with Ruffle.</p>
      </noscript>
    </section>
    <aside class="lesson-note" aria-label="Preservation note">
      <p>\u0e1a\u0e17\u0e40\u0e23\u0e35\u0e22\u0e19\u0e19\u0e35\u0e49\u0e40\u0e01\u0e47\u0e1a\u0e23\u0e31\u0e01\u0e29\u0e32\u0e08\u0e32\u0e01 Flash \u0e15\u0e49\u0e19\u0e09\u0e1a\u0e31\u0e1a \u0e41\u0e25\u0e30\u0e40\u0e1b\u0e34\u0e14\u0e14\u0e49\u0e27\u0e22 Ruffle \u0e1a\u0e19 browser \u0e2a\u0e21\u0e31\u0e22\u0e43\u0e2b\u0e21\u0e48</p>
      <p>This lesson is preserved from the original Flash version and played in modern browsers with Ruffle.</p>
    </aside>
  </main>

  <script src="../assets/js/lanna-ruffle.js"></script>
</body>
</html>
"""


def render_index() -> str:
    cards = []
    for lesson in LESSONS:
        lesson_no = html.escape(lesson["slug"].split("-")[0])
        cards.append(
            f"""      <article class="lesson-card">
        <div>
          <span class="lesson-number">{lesson_no}</span>
          <h2>{html.escape(lesson['thaiTitle'])}</h2>
          <p class="english-title">{html.escape(lesson['englishTitle'])}</p>
          <p>{html.escape(lesson['summary'])}</p>
        </div>
        <a class="start-link" href="lessons/{html.escape(lesson['slug'])}.html">Start Lesson</a>
      </article>"""
        )
    title = f"{SITE_TITLE_TH} - {SITE_TITLE_EN}"
    return f"""<!doctype html>
<html lang="th">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
{meta_tags(title, SITE_DESCRIPTION)}
  <link rel="stylesheet" href="assets/css/lanna-ruffle.css">
</head>
<body>
  <header class="archive-hero">
    <div class="hero-inner">
      <p class="eyebrow">Digital Preservation Archive</p>
      <h1>{html.escape(SITE_TITLE_TH)}</h1>
      <p class="hero-subtitle">{html.escape(SITE_TITLE_EN)}</p>
      <div class="intro-grid">
        <p>\u0e40\u0e27\u0e47\u0e1a\u0e44\u0e0b\u0e15\u0e4c\u0e19\u0e35\u0e49\u0e40\u0e01\u0e47\u0e1a\u0e23\u0e31\u0e01\u0e29\u0e32\u0e1a\u0e17\u0e40\u0e23\u0e35\u0e22\u0e19 Flash \u0e15\u0e49\u0e19\u0e09\u0e1a\u0e31\u0e1a\u0e40\u0e01\u0e35\u0e48\u0e22\u0e27\u0e01\u0e31\u0e1a\u0e2d\u0e31\u0e01\u0e29\u0e23\u0e18\u0e23\u0e23\u0e21\u0e25\u0e49\u0e32\u0e19\u0e19\u0e32 \u0e40\u0e1e\u0e37\u0e48\u0e2d\u0e43\u0e2b\u0e49\u0e1c\u0e39\u0e49\u0e40\u0e23\u0e35\u0e22\u0e19\u0e41\u0e25\u0e30\u0e1c\u0e39\u0e49\u0e2a\u0e19\u0e43\u0e08\u0e22\u0e31\u0e07\u0e40\u0e02\u0e49\u0e32\u0e16\u0e36\u0e07\u0e25\u0e33\u0e14\u0e31\u0e1a\u0e1a\u0e17\u0e40\u0e23\u0e35\u0e22\u0e19 \u0e23\u0e39\u0e1b\u0e20\u0e32\u0e1e \u0e40\u0e2a\u0e35\u0e22\u0e07 \u0e41\u0e25\u0e30\u0e1b\u0e38\u0e48\u0e21\u0e42\u0e15\u0e49\u0e15\u0e2d\u0e1a\u0e15\u0e32\u0e21\u0e17\u0e35\u0e48\u0e2d\u0e2d\u0e01\u0e41\u0e1a\u0e1a\u0e44\u0e27\u0e49\u0e40\u0e14\u0e34\u0e21</p>
        <p>This archive preserves the original Flash-based lessons and plays them in modern browsers using Ruffle, keeping the timeline, layout, animation, and interactions as close to the source as possible.</p>
      </div>
      <p class="preservation-note">For the most faithful reproduction, this version keeps the original SWF files and uses Ruffle instead of rebuilding the timeline manually.</p>
    </div>
  </header>

  <main class="archive-main">
    <section class="section-heading" aria-labelledby="lessons-title">
      <p class="eyebrow">Lessons</p>
      <h2 id="lessons-title">\u0e40\u0e25\u0e37\u0e2d\u0e01\u0e1a\u0e17\u0e40\u0e23\u0e35\u0e22\u0e19</h2>
    </section>
    <section class="lesson-grid" aria-label="Lessons">
{chr(10).join(cards)}
    </section>
  </main>

  <footer class="site-footer">
    <p>{html.escape(SITE_TITLE_TH)} / {html.escape(SITE_TITLE_EN)}</p>
    <p>Preserved from the original Flash learning resource for cultural and educational access.</p>
  </footer>
</body>
</html>
"""


def write_css(output_root: Path) -> None:
    css = r""":root {
  --paper: #f7f0df;
  --paper-deep: #eadbbd;
  --card: #fffaf0;
  --ink: #241b13;
  --muted: #6d604d;
  --line: #d7c5a0;
  --accent: #783024;
  --accent-dark: #4f1e17;
  --gold: #a9782d;
  --shadow: 0 14px 36px rgba(36, 27, 19, 0.11);
  color-scheme: light;
}

* {
  box-sizing: border-box;
}

body {
  margin: 0;
  min-height: 100vh;
  font-family: Tahoma, "Noto Sans Thai", "Segoe UI", Arial, sans-serif;
  line-height: 1.62;
  background:
    radial-gradient(circle at top left, rgba(169, 120, 45, 0.16), transparent 34rem),
    linear-gradient(180deg, var(--paper), #f2e6cc);
  color: var(--ink);
}

a {
  color: inherit;
}

.archive-hero,
.lesson-header,
.archive-main,
.stage-shell,
.site-footer {
  width: min(1180px, calc(100% - 44px));
  margin: 0 auto;
}

.archive-hero {
  padding: 58px 0 24px;
}

.hero-inner {
  border-bottom: 1px solid var(--line);
  padding-bottom: 26px;
}

.lesson-header {
  display: flex;
  align-items: end;
  justify-content: space-between;
  gap: 24px;
  padding: 34px 0 18px;
}

.archive-mark {
  display: inline-block;
  margin-bottom: 14px;
  color: var(--accent);
  font-weight: 700;
  text-decoration: none;
}

.eyebrow {
  margin: 0 0 8px;
  color: var(--accent);
  font-size: 0.78rem;
  font-weight: 700;
  letter-spacing: 0;
  text-transform: uppercase;
}

h1,
h2,
p {
  margin-top: 0;
}

h1 {
  margin-bottom: 8px;
  font-size: clamp(2.2rem, 6vw, 5rem);
  line-height: 1.06;
  letter-spacing: 0;
}

h2 {
  margin-bottom: 10px;
  font-size: clamp(1.25rem, 3vw, 2rem);
  line-height: 1.2;
}

.hero-subtitle,
.english-title {
  color: var(--muted);
  font-weight: 700;
}

.hero-subtitle {
  margin-bottom: 24px;
  font-size: clamp(1.08rem, 2vw, 1.45rem);
}

.english-title {
  margin-bottom: 10px;
  font-size: 1.04rem;
}

.lesson-summary,
.preservation-note,
.intro-grid,
.site-footer {
  color: var(--muted);
}

.intro-grid {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);
  gap: 22px;
  max-width: 1040px;
  margin-bottom: 18px;
  font-size: 1.02rem;
}

.page-nav {
  display: flex;
  flex-wrap: wrap;
  justify-content: flex-end;
  gap: 8px;
}

.button-link,
.start-link {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 42px;
  border: 1px solid var(--accent);
  border-radius: 999px;
  padding: 8px 15px;
  background: var(--accent);
  color: #fffaf0;
  font-weight: 700;
  text-decoration: none;
}

.button-link.secondary {
  border-color: var(--line);
  background: var(--card);
  color: var(--ink);
}

.button-link:hover,
.button-link:focus,
.start-link:hover,
.start-link:focus {
  background: var(--accent-dark);
  color: #fffaf0;
}

.button-link.disabled {
  opacity: 0.45;
  pointer-events: none;
}

.archive-main {
  padding: 18px 0 58px;
}

.section-heading {
  margin-bottom: 16px;
}

.lesson-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 16px;
}

.lesson-card {
  display: flex;
  min-height: 245px;
  flex-direction: column;
  justify-content: space-between;
  gap: 18px;
  border: 1px solid var(--line);
  border-radius: 16px;
  padding: 22px;
  background: rgba(255, 250, 240, 0.92);
  box-shadow: var(--shadow);
}

.lesson-card p {
  color: var(--muted);
}

.lesson-number {
  display: inline-grid;
  place-items: center;
  width: 40px;
  height: 40px;
  margin-bottom: 20px;
  border: 1px solid rgba(255, 250, 240, 0.5);
  border-radius: 50%;
  background: var(--accent);
  color: #fffaf0;
  font-weight: 700;
}

.stage-shell {
  padding: 8px 0 46px;
}

.stage-card {
  display: grid;
  place-items: center;
  min-height: 650px;
  border: 1px solid var(--line);
  border-radius: 18px;
  padding: 18px;
  background: rgba(255, 250, 240, 0.94);
  box-shadow: var(--shadow);
}

.ruffle-stage {
  display: grid;
  place-items: center;
  width: 100%;
  min-height: 590px;
}

.ruffle-stage ruffle-player,
.ruffle-stage object,
.ruffle-stage embed {
  display: block;
  width: min(100%, 980px);
  height: min(75vh, 735px);
  min-height: 560px;
  border-radius: 8px;
  background: #000;
}

.lesson-note {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);
  gap: 18px;
  margin-top: 14px;
  border: 1px solid var(--line);
  border-radius: 14px;
  padding: 14px 16px;
  background: rgba(255, 250, 240, 0.62);
}

.lesson-note p,
.site-footer p {
  margin-bottom: 0;
}

.loading-message,
.error-message {
  margin: 0;
  color: var(--muted);
  text-align: center;
}

.error-message {
  color: var(--accent-dark);
  font-weight: 700;
}

.site-footer {
  border-top: 1px solid var(--line);
  padding: 22px 0 34px;
  font-size: 0.95rem;
}

@media (max-width: 860px) {
  .archive-hero,
  .lesson-header,
  .archive-main,
  .stage-shell,
  .site-footer {
    width: min(100% - 28px, 1180px);
  }

  .lesson-header,
  .intro-grid,
  .lesson-note {
    grid-template-columns: 1fr;
  }

  .lesson-header {
    align-items: stretch;
    flex-direction: column;
  }

  .page-nav {
    justify-content: flex-start;
  }

  .stage-card {
    min-height: 470px;
    padding: 10px;
  }

  .ruffle-stage {
    min-height: 430px;
  }

  .ruffle-stage ruffle-player,
  .ruffle-stage object,
  .ruffle-stage embed {
    height: 68vh;
    min-height: 390px;
  }
}

@media (max-width: 560px) {
  .archive-hero {
    padding-top: 34px;
  }

  .button-link,
  .start-link {
    width: 100%;
  }

  .lesson-card {
    min-height: 220px;
  }
}
"""
    (output_root / "assets" / "css" / "lanna-ruffle.css").write_text(css, encoding="utf-8")


def write_js(output_root: Path) -> None:
    js = r"""(() => {
  const MAX_WAIT_MS = 8000;
  const CHECK_INTERVAL_MS = 80;

  function showError(stage, message) {
    stage.replaceChildren();
    const error = document.createElement("p");
    error.className = "error-message";
    error.textContent = message;
    stage.append(error);
  }

  function waitForRuffle(startedAt) {
    if (window.RufflePlayer) {
      return Promise.resolve(window.RufflePlayer);
    }
    if (Date.now() - startedAt > MAX_WAIT_MS) {
      return Promise.reject(new Error("Ruffle could not be loaded. Please check the network connection and reload this page."));
    }
    return new Promise((resolve, reject) => {
      window.setTimeout(() => {
        waitForRuffle(startedAt).then(resolve).catch(reject);
      }, CHECK_INTERVAL_MS);
    });
  }

  function sizePlayer(player) {
    player.style.width = "min(100%, 980px)";
    player.style.height = "min(75vh, 735px)";
  }

  async function createPlayer(stage, swfPath) {
    try {
      const RufflePlayer = await waitForRuffle(Date.now());
      const ruffle = RufflePlayer.newest();
      const player = ruffle.createPlayer();
      sizePlayer(player);
      stage.replaceChildren();
      stage.append(player);
      await player.load(swfPath);
    } catch (error) {
      const message = error && error.message ? error.message : String(error);
      showError(stage, `This preserved Flash lesson could not be opened with Ruffle. ${message}`);
    }
  }

  function boot() {
    const stage = document.getElementById("ruffle-stage");
    if (!stage) {
      return;
    }
    const swfPath = stage.dataset.swf;
    if (!swfPath) {
      showError(stage, "This lesson page is missing its SWF file path.");
      return;
    }
    createPlayer(stage, swfPath);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot, { once: true });
  } else {
    boot();
  }
})();
"""
    (output_root / "assets" / "js" / "lanna-ruffle.js").write_text(js, encoding="utf-8")


def write_readme(output_root: Path, source_root: Path) -> None:
    readme = f"""# Lanna Dhamma Script Ruffle Archive

This is the working Ruffle version of the Lanna Dhamma Script learning archive. It is the recommended publication version for now because it preserves the original SWF lessons and plays them in modern browsers with Ruffle.

The pure HTML5 rebuild from extracted assets was attempted first, but it was not faithful enough. The extraction preserved many images, text files, buttons, frames, sprites, and ActionScript fragments, but the original Flash timeline, layers, transitions, and behavior relationships were not recoverable well enough for an accurate lesson experience.

Ruffle is used here because it runs the original SWF files directly. This keeps the layout, animation, buttons, sound, and ActionScript behavior much closer to the original website without requiring Adobe Flash Player.

## Paths

- Source SWF folder: `{source_root}`
- Output folder: `{output_root}`

The original SWF files are not modified. The builder copies them into `assets/swf` with safe ASCII filenames.

## Build

```powershell
python .\\80dhamlanna_ruffle\\tools\\build_ruffle_archive.py
```

## Inspect

```powershell
python .\\80dhamlanna_ruffle\\tools\\inspect_swf_files.py
```

This writes:

- `swf_inventory.md`
- `swf_inventory.json`

## Preview

```powershell
python -m http.server 8080 -d .\\80dhamlanna_ruffle
```

Open:

```text
http://localhost:8080
```

## Known Limitation

Ruffle is very good but may not support every Flash feature perfectly.

## Future Plan

Use this Ruffle version as the visual and behavioral reference while rebuilding selected lessons as true HTML5 later.
"""
    (output_root / "README.md").write_text(readme, encoding="utf-8")


def main() -> int:
    source_root, output_root = roots()
    ensure(output_root / "assets" / "swf")
    ensure(output_root / "assets" / "css")
    ensure(output_root / "assets" / "js")
    ensure(output_root / "lessons")
    ensure(output_root / "tools")

    print(f"Building Ruffle archive from: {source_root}")
    warnings = copy_swfs(source_root, output_root)

    write_css(output_root)
    write_js(output_root)
    write_readme(output_root, source_root)
    (output_root / "index.html").write_text(render_index(), encoding="utf-8")
    (output_root / "lessons.json").write_text(json.dumps(LESSONS, ensure_ascii=False, indent=2), encoding="utf-8")

    for index, lesson in enumerate(LESSONS):
        page = output_root / "lessons" / f"{lesson['slug']}.html"
        page.write_text(render_lesson_page(lesson, index), encoding="utf-8")
        print(f"Wrote {page.relative_to(output_root)}")

    if warnings:
        print(f"Completed with {len(warnings)} warning(s).")
    else:
        print("Completed without warnings.")
    print(f"Wrote archive to: {output_root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
