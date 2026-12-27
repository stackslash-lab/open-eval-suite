# StackSlash Open Eval Suite

> **Stop trusting `$/1M token` tables. Measure `Cost per 1,000 Passing Prod Runs`.**

By **[Zero | StackSlash](https://x.com/stackslashai)** — *AI Margin Engineering for AI Micro-Agencies & Bootstrapped AI SaaS.*

## Why This Repo Exists
Most LLM benchmarks test clean textbook prompts and ignore what destroys production margins:
- Silent JSON schema failures and broken client webhooks
- Hidden retry multipliers (`HTTP 429`, timeouts, malformed fields)
- Line-item math hallucinations on messy real-world B2B payloads
- Data privacy leaks from consumer/non-ZDR endpoints

This open-source suite stress-tests **Frontier-only**, **ZDR Open-Weight**, and **2-Tier ZDR Router** stacks on messy B2B payloads and calculates the only metric that matters to your P&L:

```text
Cost per 1,000 Passing Prod Runs = (Base Spend + Retry Spend + Fallback Spend) / Valid Schema Outputs × 1,000
```

## Architecture Tested (2-Tier ZDR Router)
```text
Messy B2B Payload
       │
       ▼
[Tier 0: Deterministic Pre-Filter] ($0.00 — catches malformed/empty noise)
       │
       ▼
[Tier 1: ZDR Open-Weight Worker] (OpenRouter with data_collection="deny")
       │  └── Strict Schema + Math Reconciliation Check
       │        ├── PASS (~85–90%) ──► Return Valid JSON
       │        └── FAIL (~10–15%) ──► Escalate ▼
       ▼
[Tier 2: Frontier Reasoning Fallback] (Handles hard edge cases only)
       │
       ▼
[Hard Cost-Cap Circuit Breaker] (Halts execution if spend exceeds budget cap)
```

## Quick Start (Zero External Dependencies — Python 3.10+)

```bash
# 1. Verify environment
bash preflight-check.sh

# 2. Dry-run pipeline verification ($0 API spend)
python src/run_eval.py --dry-run

# 3. Run live ZDR benchmark via OpenRouter (hard-capped at $2.00 by default)
export OPENROUTER_API_KEY="sk-or-v1-..."
python src/run_eval.py --live --max-budget 2.00 --limit 25
```

Raw CSV logs and Markdown scorecards are automatically written to `results/`.

## Links & Resources
- **Weekly Production Teardowns & Free Router Kit**: https://stackslash.beehiiv.com
- **Interactive AI Margin Leak Calculator**: `calc.stackslash.io`
- **Follow Live Benchmarks on X**: https://x.com/stackslashai

## License
MIT License — reproduce, fork, and challenge our numbers. If you find a bug in our eval harness, open an Issue; we publish transparent diff commits within 2 hours.
