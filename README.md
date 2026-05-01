# Hyperliquid API Skill

Agent skill for working with the Hyperliquid public API, including REST info
queries, signed exchange actions, WebSocket subscriptions, signing pitfalls,
nonce handling, asset IDs, rate limits, and common error responses.

## Install

```bash
npx skills add chensirui2008/hyperliquid-api-skill --skill hyperliquid-api
```

## Contents

- `hyperliquid-api/SKILL.md`: trigger description and workflow.
- `hyperliquid-api/references/`: focused API reference notes.
- `hyperliquid-api/scripts/query_docs.py`: helper for refreshing official
  Hyperliquid GitBook pages or asking page-scoped questions.
