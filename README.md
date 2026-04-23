# local-ai-cost-optimizer

**How much are you actually paying for AI tools you could own?**

This tool audits your current SaaS AI spend and shows you what a local-first replacement stack costs — in hardware, electricity, and ongoing fees.

Typical result: **$500–$1,500/month saved** once local infrastructure is running.

---

## Quick Start

```bash
python cost_calculator.py --input examples/sample-saas-stack.csv
```

Or run interactively:

```bash
python cost_calculator.py
```

---

## Sample Output

```
=== ZERO CLOUD TAX AUDIT ===

Current monthly SaaS spend:
  OpenAI API                      $  286/mo
  Zapier                          $   88/mo
  Intercom                        $  160/mo
  ──────────────────────────────────────
  TOTAL                           $  534/mo   ($6,408/yr)

Local-first replacement:
  Ollama + Open WebUI            $0/mo  (Llama 3 / Qwen 3 / Gemma 3)
  n8n self-hosted                $0/mo  (Full workflow engine, no seat limits)
  n8n + Ollama                   $0/mo  (Support automation, no subscription)
  ──────────────────────────────────────
  Electricity (24/7 inference)   ~$15/mo

Hardware (one-time):
  Tier 1 — Budget GPU rig        ~$800    →  payback ~1.5 months
  Tier 2 — Mid-range node        ~$1,800  →  payback ~3.4 months
  Tier 3 — Pro homelab           ~$4,000  →  payback ~7.6 months

Annual net saving (after electricity): ~$6,228
5-year saving: ~$31,140

──────────────────────────────────────────
Full guide + hardware BOM: https://zerocloudtax.com
Book an assessment:        https://zerocloudtax.com/audit/
──────────────────────────────────────────
```

---

## Supported Tool Mappings

| SaaS Tool | Local Alternative | Notes |
|-----------|-------------------|-------|
| OpenAI API | Ollama + Open WebUI | Llama 3, Qwen 3, Gemma 3 |
| Anthropic API | Ollama | Local reasoning models |
| Zapier (AI features) | n8n self-hosted | Full workflow engine, no seat limits |
| Make.com | n8n self-hosted | Owned infrastructure |
| Jasper / Copy.ai | Ollama + Open WebUI | Your prompts, your data |
| Midjourney | Fooocus / ComfyUI | SDXL quality on 8GB GPU |
| ElevenLabs | Coqui TTS / Whisper | Local voice, offline capable |
| Notion AI | Ollama + Obsidian | Private notes + local inference |
| HubSpot AI | n8n + local LLM | CRM automation on your hardware |
| Intercom AI | n8n + Ollama | Support automation, no subscription |

---

## Hardware Tiers

### Tier 1 — Budget (~$800)
- Any desktop with RTX 3060 12GB or RX 6700 XT
- Runs 7B–8B models fast, 12B models acceptably
- Good for: content, automation, basic chat

### Tier 2 — Mid-range (~$1,800)
- RTX 4070 Ti / RTX 5070 laptop (8GB)
- Runs 12B–27B models comfortably
- Good for: full automation stack, multi-model routing

### Tier 3 — Pro (~$4,000+)
- Mac Studio M2 Ultra or RTX 4090
- Runs 70B models, concurrent inference
- Good for: agency-level throughput, client deployments

---

## The Reference Stack

```
Speed node   → RTX 5070 laptop (8GB) — fast inference, Ollama API
Reasoning    → Mac Studio M1 Max (32GB) — deep reasoning, long context
Automation   → n8n self-hosted — workflow engine, zero API costs
Publishing   → Ghost self-hosted — newsletter + membership
Networking   → Tailscale — private mesh, no open ports
```

Monthly AI SaaS cost: **$0**
Electricity: ~$15/month

---

## Links

- **Full guide + hardware BOM**: [zerocloudtax.com](https://zerocloudtax.com)
- **Free newsletter**: Zero Cloud Tax Brief — weekly local AI ops
- **Assessment**: [zerocloudtax.com/audit/](https://zerocloudtax.com/audit/) — $499, scope your migration before you build
- **Pocket Node**: [zerocloudtax.com/pocket-node/](https://zerocloudtax.com/pocket-node/) — local inference on Android

---

## License

MIT. Fork it, use it for clients, sell the savings.
