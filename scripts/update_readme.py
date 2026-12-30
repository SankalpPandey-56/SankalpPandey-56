#!/usr/bin/env python3
"""scripts/update_readme.py
Updates dynamic sections of README.md:
  1. <!-- START_SECTION:daily_tip -->
  2. <!-- START_SECTION:pr_telemetry -->
Uses pure Python standard library.
"""
import datetime
import json
import os
import re
import urllib.request

USERNAME = "SankalpPandey-56"
README_PATH = os.path.join(os.path.dirname(__file__), "..", "README.md")

TIPS = [
    "In Unix, pseudo-terminals (PTYs) decouple the display terminal from the executing process, allowing programs like `termlens` to run full terminal applications headlessly with true ANSI sequence fidelity.",
    "Rust's borrow checker guarantees memory safety and data-race prevention at compile time without requiring a garbage collector.",
    "Declarative orchestration with tools like Kestra allows complex multi-step dependency graphs to be version-controlled and tested as code.",
    "Three.js leverages WebGL to render hardware-accelerated 3D scenes right inside the browser canvas without plugins.",
    "Accelerometers in modern MacBooks can be queried via low-level I/O Kit frameworks, turning physical lid taps into input triggers.",
    "Git commits are immutable snapshots of your repository tree identified by cryptographic hashes, not file diffs.",
    "Irreversible system actions (such as dropping databases or yanking packages) benefit significantly from proactive audit trails and human approval guardrails.",
    "Minimizing heap allocations in inner loops is often the fastest path to double performance in systems-level software.",
    "Go's lightweight goroutines and CSP channels provide seamless concurrency with minimal memory overhead compared to traditional OS threads.",
    "Using HTTP/2 or HTTP/3 multiplexing eliminates head-of-line blocking for concurrent network streams.",
    "Safe systems code isolates `unsafe` blocks into well-tested, tightly scoped abstractions that rigorously enforce invariants."
]

REPO_DESCRIPTIONS = {
    "batrapulkit/squidbrake": "AI agent change control, human-in-the-loop governance & audit trails",
    "FROWNINGdev/orm-lens": "Automated migration risk analysis & schema intelligence for ORMs",
    "SankalpPandey-56/Beyond-2D": "AI spatial engine converting 2D floor plans into interactive 3D",
    "vyncint/termlens": "Headless end-to-end testing engine for CLI & TUI apps in Rust",
    "Avenx-JS/avenx-js": "Compiler-driven JavaScript framework with proxy-based reactivity",
    "activist-org/activist": "Community platform connecting grassroots activists & organizations",
    "kestra-io/blueprints": "Official declarative workflow blueprints for Kestra orchestration",
    "supabase/supabase-js": "Official isomorphic JavaScript/TypeScript client for Supabase",
    "pypa/twine": "Standard utility for publishing Python packages to PyPI",
    "arc53/DocsGPT": "Open-source documentation assistant and knowledge-base search engine"
}

def get_daily_tip():
    now = datetime.datetime.now(datetime.timezone.utc)
    return f"<!-- daily-sync: {now.strftime('%Y-%m-%d')} -->"

PR_SVG_PATH = os.path.join(os.path.dirname(__file__), "..", "assets", "pr-stats.svg")

def render_pr_svg(merged, ratio):
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 495 112" width="495" height="112" role="img" aria-label="OS Stats: {merged} PRs merged, {ratio}% merge rate">
  <style>
    .bg {{
      fill: #161b22;
      stroke: #30363d;
      stroke-width: 1;
    }}
    .divider {{
      stroke: #30363d;
      stroke-width: 1;
    }}
    .header {{
      font-family: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace;
      font-size: 11px;
      font-weight: 600;
      letter-spacing: 1.5px;
      fill: #8b949e;
      text-anchor: middle;
      opacity: 0;
      animation: fadeUp 0.45s ease-out 0.05s forwards;
    }}
    .num {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
      font-size: 26px;
      font-weight: 700;
      text-anchor: middle;
      opacity: 0;
      animation: fadeUp 0.5s cubic-bezier(0.22, 1, 0.36, 1) 0.18s forwards;
    }}
    .num-white {{ fill: #e6edf3; }}
    .num-accent {{ fill: #D4846A; }}
    .label {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
      font-size: 12px;
      fill: #8b949e;
      text-anchor: middle;
      opacity: 0;
      animation: fadeUp 0.5s cubic-bezier(0.22, 1, 0.36, 1) 0.28s forwards;
    }}
    @keyframes fadeUp {{
      from {{ opacity: 0; transform: translateY(4px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .header, .num, .label {{ animation: none; opacity: 1; }}
    }}
  </style>

  <rect x="0.5" y="0.5" width="494" height="111" rx="5" class="bg" />
  <text x="247.5" y="25" class="header">OS STATS</text>

  <line x1="247.5" y1="38" x2="247.5" y2="96" class="divider" />

  <text x="124" y="68" class="num num-white">{merged}</text>
  <text x="124" y="90" class="label">Total PRs Merged</text>

  <text x="371" y="68" class="num num-accent">{ratio}%</text>
  <text x="371" y="90" class="label">Merge Rate</text>
</svg>
"""
    os.makedirs(os.path.dirname(PR_SVG_PATH), exist_ok=True)
    with open(PR_SVG_PATH, "w", encoding="utf-8") as f:
        f.write(svg)

def get_pr_telemetry():
    token = os.environ.get("GITHUB_TOKEN")
    headers = {"User-Agent": f"{USERNAME}-profile-updater"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    def fetch_json(url):
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=10) as resp:
            return json.loads(resp.read().decode("utf-8"))

    try:
        total = fetch_json(f"https://api.github.com/search/issues?q=author:{USERNAME}+type:pr")["total_count"]
        merged = fetch_json(f"https://api.github.com/search/issues?q=author:{USERNAME}+type:pr+is:merged")["total_count"]
        ratio = round((merged / total * 100)) if total > 0 else 0
        render_pr_svg(merged, ratio)
        return '<img src="./assets/pr-stats.svg" alt="OS Stats" />'
    except Exception as e:
        print(f"PR telemetry fetch failed: {e}")
        return None

def replace_section(content, section_name, new_data):
    pattern = rf"<!-- START_SECTION:{section_name} -->.*?<!-- END_SECTION:{section_name} -->"
    if not re.search(pattern, content, flags=re.DOTALL):
        return content
    replacement = f"<!-- START_SECTION:{section_name} -->\n{new_data}\n<!-- END_SECTION:{section_name} -->"
    return re.sub(pattern, replacement, content, flags=re.DOTALL)

def main():
    if not os.path.exists(README_PATH):
        print(f"File not found: {README_PATH}")
        return

    with open(README_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    tip = get_daily_tip()
    telemetry = get_pr_telemetry()

    content = replace_section(content, "daily_tip", tip)
    if telemetry:
        content = replace_section(content, "pr_telemetry", telemetry)

    with open(README_PATH, "w", encoding="utf-8") as f:
        f.write(content)
    print("Successfully updated README.md with daily tip and live PR telemetry!")

if __name__ == "__main__":
    main()
