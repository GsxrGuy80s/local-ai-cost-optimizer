#!/usr/bin/env python3
"""
local-ai-cost-optimizer
Audit your SaaS AI spend and calculate local-first savings.
https://zerocloudtax.com
"""

import csv
import sys
import argparse
from pathlib import Path

TOOL_MAP = {
    "openai": ("Ollama + Open WebUI", "Llama 3 / Qwen 3 / Gemma 3"),
    "anthropic": ("Ollama", "Local reasoning models"),
    "zapier": ("n8n self-hosted", "Full workflow engine, no seat limits"),
    "make": ("n8n self-hosted", "Owned infrastructure"),
    "jasper": ("Ollama + Open WebUI", "Your prompts, your data"),
    "copy.ai": ("Ollama + Open WebUI", "Local LLM generation"),
    "midjourney": ("Fooocus / ComfyUI", "SDXL quality on 8GB GPU"),
    "elevenlabs": ("Coqui TTS / Whisper", "Local voice, offline capable"),
    "notion ai": ("Ollama + Obsidian", "Private notes + local inference"),
    "hubspot": ("n8n + local LLM", "CRM automation on your hardware"),
    "intercom": ("n8n + Ollama", "Support automation, no subscription"),
}

HARDWARE_TIERS = [
    ("Tier 1 — Budget GPU rig", 800),
    ("Tier 2 — Mid-range node", 1800),
    ("Tier 3 — Pro homelab", 4000),
]

ELECTRICITY = 15  # $/month average


def match_tool(name: str):
    name_lower = name.lower()
    for key, val in TOOL_MAP.items():
        if key in name_lower:
            return val
    return None


def run_audit(tools: list) -> None:
    print("\n=== ZERO CLOUD TAX AUDIT ===\n")

    print("Current monthly SaaS spend:")
    total = 0.0
    rows = []
    for t in tools:
        name = t.get("tool", t.get("name", "Unknown"))
        try:
            cost = float(str(t.get("monthly_cost", t.get("cost", 0))).replace("$", "").replace(",", ""))
        except ValueError:
            cost = 0.0
        total += cost
        rows.append((name, cost))

    for name, cost in rows:
        print(f"  {name:<30} ${cost:>7.0f}/mo")

    print(f"  {'─' * 42}")
    print(f"  {'TOTAL':<30} ${total:>7.0f}/mo   (${total * 12:,.0f}/yr)\n")

    print("Local-first replacement:")
    for name, _ in rows:
        match = match_tool(name)
        if match:
            local_name, note = match
            print(f"  {local_name:<32} $0/mo  ({note})")
        else:
            print(f"  [manual review needed for: {name}]")

    print(f"  {'─' * 42}")
    print(f"  {'Electricity (24/7 inference)':<32} ~${ELECTRICITY}/mo\n")

    net_saving = total - ELECTRICITY
    print("Hardware (one-time):")
    for tier_name, hw_cost in HARDWARE_TIERS:
        if net_saving > 0:
            payback = hw_cost / net_saving
            print(f"  {tier_name:<35} ~${hw_cost:,}  →  payback ~{payback:.1f} months")
        else:
            print(f"  {tier_name:<35} ~${hw_cost:,}")

    if net_saving > 0:
        annual = net_saving * 12
        print(f"\nAnnual net saving (after electricity): ~${annual:,.0f}")
        print(f"5-year saving: ~${annual * 5:,.0f}")

    print("\n" + "─" * 44)
    print("Full guide + hardware BOM: https://zerocloudtax.com")
    print("Book an assessment:        https://zerocloudtax.com/audit/")
    print("─" * 44 + "\n")


def interactive_mode() -> None:
    print("Zero Cloud Tax — SaaS Cost Audit")
    print("Enter your AI/automation tools. Leave name blank to finish.\n")
    tools = []
    while True:
        name = input("Tool name (e.g. OpenAI, Zapier): ").strip()
        if not name:
            break
        cost_str = input(f"Monthly cost for {name} ($): ").strip().replace("$", "")
        try:
            cost = float(cost_str)
        except ValueError:
            print("  Invalid cost — skipping")
            continue
        tools.append({"tool": name, "monthly_cost": cost})

    if not tools:
        print("No tools entered.")
        return
    run_audit(tools)


def csv_mode(path: str) -> None:
    p = Path(path)
    if not p.exists():
        print(f"File not found: {path}")
        sys.exit(1)
    tools = []
    with open(p, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            tools.append(row)
    if not tools:
        print("CSV is empty.")
        sys.exit(1)
    run_audit(tools)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Audit your SaaS AI spend vs local-first alternative"
    )
    parser.add_argument(
        "--input", "-i",
        help="Path to CSV (columns: tool, monthly_cost)",
        default=None,
    )
    args = parser.parse_args()
    if args.input:
        csv_mode(args.input)
    else:
        interactive_mode()


if __name__ == "__main__":
    main()
