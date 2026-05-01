# API Basics

Source pages:

- https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api.md
- https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/notation.md
- https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/asset-ids.md
- https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/tick-and-lot-size.md
- https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/nonces-and-api-wallets.md
- https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/activation-gas-fee.md
- https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/optimizing-latency.md

## Base URLs

- Mainnet REST: `https://api.hyperliquid.xyz`
- Testnet REST: `https://api.hyperliquid-testnet.xyz`
- Mainnet WebSocket: `wss://api.hyperliquid.xyz/ws`
- Testnet WebSocket: `wss://api.hyperliquid-testnet.xyz/ws`

## SDK Preference

Prefer official/community SDKs for signing and payload construction:

- Python SDK: https://github.com/hyperliquid-dex/hyperliquid-python-sdk
- Community Rust SDK: https://github.com/infinitefield/hypersdk
- Community TypeScript SDKs: https://github.com/nktkas/hyperliquid and https://github.com/nomeida/hyperliquid
- CCXT integration: https://docs.ccxt.com/#/exchanges/hyperliquid

## Notation

- `px`: price.
- `sz`: size in coin/base units.
- `szi`: signed size; positive means long, negative means short.
- `ntl`: notional, `px * sz`.
- `side`: `B` is bid/buy, `A` is ask/short. Trade side is the aggressing side.
- `asset`: integer asset ID used in exchange actions.
- `tif`: time in force. `Gtc` good until canceled, `Alo` add liquidity only/post only, `Ioc` immediate or cancel.

## Asset IDs

- Perps: `asset` is the index of the coin in the `meta` info response. Example: `BTC = 0` on mainnet.
- Builder-deployed perps: `100000 + perp_dex_index * 10000 + index_in_meta`. Names use `{dex}:{coin}`.
- Spot: `10000 + spotInfo["index"]`, where `spotInfo` comes from `spotMeta` for the desired base/quote pair.
- Spot ID is not token ID; mainnet and testnet IDs differ.
- Outcomes: `encoding = 10 * outcome + side`, side must be `0` or `1`; spot coin is `#<encoding>`, token name is `+<encoding>`, asset ID is `100000000 + encoding`.

## Precision Rules

- Prices can have at most 5 significant figures.
- Prices can have no more than `MAX_DECIMALS - szDecimals` decimal places, where `MAX_DECIMALS` is `6` for perps and `8` for spot.
- Integer prices are always allowed.
- Sizes must respect `szDecimals` from the asset metadata.
- Remove trailing zeroes when signing.

## API Wallets and Nonces

- API wallets are also called agent wallets. They sign on behalf of the master account or subaccounts.
- Query account state with the actual master, subaccount, or vault address, not the agent wallet address.
- API wallet nonce state may be pruned if the wallet is deregistered, expires, or the registering account no longer has funds. Do not reuse old API wallet addresses programmatically.
- Hyperliquid stores the 100 highest nonces per signer. A new transaction nonce must be larger than the smallest stored nonce and must not have been used before.
- Nonces must be within `(T - 2 days, T + 1 day)`, where `T` is the block unix timestamp in milliseconds.
- Nonces are tracked per signer/private key. Use separate API wallets for parallel trading processes, subaccounts, or vault sessions when possible.

## Activation Gas

- New HyperCore accounts require 1 quote token fee for the first transaction where the new account is the destination.
- Unactivated accounts cannot send CoreWriter actions.

## Latency Notes

- Use WebSockets for low-latency real-time data.
- Latency-sensitive traders can run a non-validating node, disable output file buffering, build local books from node output, and invalidate pending nonces with `noop` instead of repeatedly sending cancels.
