"""
caveman_test.py — measures caveman skill effectiveness in OpenCode.

Runs each prompt twice via `opencode run` (a fresh session each time):
  1. plain — baseline response
  2. "/caveman <prompt>" — triggers the caveman command (.opencode/commands/caveman.md)
Then compares word counts and saves results to skills/tests/results/caveman.md.

No API key needed — uses your existing OpenCode auth.

Usage:
    python3 skills/tests/caveman/caveman_test.py
"""

import subprocess
import os
import re

ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")

PROMPTS = [
    "Explain what a React hook is and when you'd use useState vs useReducer.",
    "Why would a Python async function return a coroutine object instead of the actual result?",
]


# Override if your default OpenCode model doesn't support tool use
# (needed to load skills), e.g.:
#   OPENCODE_TEST_MODEL=openrouter/anthropic/claude-sonnet-4.6 python3 test/caveman_test.py
MODEL = os.environ.get("OPENCODE_TEST_MODEL")


def run(message):
    cmd = ["opencode", "run"]
    if MODEL:
        cmd += ["-m", MODEL]
    cmd.append(message)
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    return _clean(result.stdout)


def _clean(raw):
    """Strip OpenCode terminal chrome: ANSI codes, model header, tool/skill indicators."""
    text = ANSI_RE.sub("", raw)
    lines = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith(">") and "·" in stripped:  # "> build · anthropic/..."
            continue
        if stripped.startswith("→"):  # "→ Skill "caveman"" tool-invocation indicator
            continue
        lines.append(line)
    return "\n".join(lines).strip()


def word_count(text):
    return len(text.split())


def main():
    rows = []
    for i, prompt in enumerate(PROMPTS, 1):
        print(f"[{i}/{len(PROMPTS)}] {prompt[:60]}...")

        print("  normal...", end="", flush=True)
        normal = run(prompt)
        nw = word_count(normal)
        print(f" {nw} words")

        print("  caveman...", end="", flush=True)
        cave = run(f"/caveman {prompt}")
        cw = word_count(cave)
        print(f" {cw} words")

        saved = nw - cw
        pct = round(saved / nw * 100) if nw else 0
        print(f"  saved={pct}%\n")
        rows.append((prompt, nw, cw, saved, pct, normal, cave))

    total_normal = sum(r[1] for r in rows)
    total_caveman = sum(r[2] for r in rows)
    total_saved = total_normal - total_caveman
    total_pct = round(total_saved / total_normal * 100) if total_normal else 0

    print(f"Total: {total_normal} → {total_caveman} words  ({total_pct}% reduction)")
    results_path = _write_results(rows, total_normal, total_caveman, total_pct)
    print(f"Results saved to {results_path}")


def _write_results(rows, total_normal, total_caveman, total_pct):
    lines = [
        "# Caveman Skill — Test Results (OpenCode)\n",
        "Runner: `opencode run`  |  Metric: word count\n",
        "## Word Counts\n",
        "| # | Prompt | Normal | Caveman | Saved | % |",
        "|---|--------|--------|---------|-------|---|",
    ]
    for i, (prompt, n, c, saved, pct, _, _) in enumerate(rows, 1):
        short = prompt[:55] + "..." if len(prompt) > 55 else prompt
        lines.append(f"| {i} | {short} | {n} | {c} | {saved} | {pct}% |")
    lines.append(
        f"| **Total** | | **{total_normal}** | **{total_caveman}** | "
        f"**{total_normal - total_caveman}** | **{total_pct}%** |"
    )

    lines += ["\n## Response Comparisons\n"]
    for i, (prompt, n, c, saved, pct, normal_text, caveman_text) in enumerate(rows, 1):
        lines += [
            f"### {i}. {prompt}\n",
            f"**Normal** ({n} words):\n",
            f"{normal_text}\n",
            f"**Caveman** ({c} words):\n",
            f"{caveman_text}\n",
        ]

    results_dir = os.path.join(os.path.dirname(__file__), "..", "results")
    os.makedirs(results_dir, exist_ok=True)
    results_path = os.path.join(results_dir, "caveman.md")
    with open(results_path, "w") as f:
        f.write("\n".join(lines))
    return results_path


if __name__ == "__main__":
    main()
