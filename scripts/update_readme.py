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

def render_pr_svg(merged):
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 40" width="260" height="40" role="img" aria-label="{merged} PRs merged">
  <style>
    .pill {{
      fill: #161b22;
      stroke: #30363d;
      stroke-width: 1;
      animation: borderPulse 4.5s ease-in-out infinite;
    }}
    .pulse-ring {{
      fill: none;
      stroke: #D4846A;
      stroke-width: 1.5;
      transform-origin: 24px 20px;
      animation: ring 2.4s cubic-bezier(0.22, 1, 0.36, 1) infinite;
    }}
    .dot {{
      fill: #D4846A;
    }}
    .merge-icon {{
      fill: none;
      stroke: #D4846A;
      stroke-width: 1.8;
      stroke-linecap: round;
      stroke-linejoin: round;
    }}
    .txt {{
      font-family: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace;
      font-size: 13px;
      fill: #e6edf3;
      animation: fadeIn 0.6s ease-out forwards;
    }}
    .num {{
      fill: #D4846A;
      font-weight: 700;
    }}
    @keyframes ring {{
      0% {{ transform: scale(0.8); opacity: 0.9; }}
      70% {{ transform: scale(2.1); opacity: 0; }}
      100% {{ transform: scale(2.1); opacity: 0; }}
    }}
    @keyframes borderPulse {{
      0%, 100% {{ stroke: #30363d; }}
      50% {{ stroke: #D4846A; stroke-opacity: 0.55; }}
    }}
    @keyframes fadeIn {{
      from {{ opacity: 0; transform: translateY(3px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .pill, .pulse-ring, .txt {{ animation: none; }}
      .pulse-ring {{ opacity: 0; }}
    }}
  </style>
  <rect x="0.5" y="0.5" width="259" height="39" rx="20" class="pill" />
  <circle cx="24" cy="20" r="4" class="pulse-ring" />
  <circle cx="24" cy="20" r="3.5" class="dot" />
  <g transform="translate(38, 12)" class="merge-icon">
    <circle cx="4" cy="4" r="2.2" />
    <circle cx="4" cy="12" r="2.2" />
    <circle cx="12" cy="12" r="2.2" />
    <path d="M4 6.2v3.6" />
    <path d="M6.2 4h3.3a2.5 2.5 0 0 1 2.5 2.5v3.3" />
  </g>
  <text x="64" y="24.5" class="txt"><tspan class="num">{merged}</tspan> PRs merged</text>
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
        merged = fetch_json(f"https://api.github.com/search/issues?q=author:{USERNAME}+type:pr+is:merged")["total_count"]
        render_pr_svg(merged)
        return '<img src="./assets/pr-stats.svg" alt="Merged PRs" />'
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
