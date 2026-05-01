# Signing, Limits, and Errors

Source pages:

- https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/signing.md
- https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/rate-limits-and-user-limits.md
- https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/error-responses.md
- https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/priority-fees.md

## Signing Pitfalls

Prefer an SDK. Incorrect signatures often recover a different signer and produce errors such as "User or API Wallet ... does not exist" or "Must deposit before performing actions"; the returned address may change across inputs.

Common causes:

- Confusing the two signing schemes: Python SDK `sign_l1_action` vs `sign_user_signed_action`.
- Changing msgpack field order.
- Keeping trailing zeroes on numbers.
- Using uppercase address characters. Lower-case addresses before signing and sending.
- Assuming local signer recovery proves the exchange payload is correct.

## IP Rate Limits

- REST requests share an aggregate IP weight limit of 1200 per minute.
- Documented `exchange` requests have weight `1 + floor(batch_length / 40)`.
- `info` requests with weight 2: `l2Book`, `allMids`, `clearinghouseState`, `orderStatus`, `spotClearinghouseState`, `exchangeStatus`.
- `info` request with weight 60: `userRole`.
- Other documented `info` requests generally have weight 20.
- Some response-heavy `info` endpoints add weight per returned items, including fills, funding, historical orders, TWAP histories, delegation histories, and candle snapshots.
- Explorer API requests have weight 40; large historical block requests should use S3 where applicable.

## WebSocket Limits

- Maximum 10 WebSocket connections.
- Maximum 30 new WebSocket connections per minute.
- Maximum 1000 subscriptions.
- Maximum 10 unique users across user-specific subscriptions.
- Maximum 2000 messages sent to Hyperliquid per minute across all WebSocket connections.
- Maximum 100 simultaneous in-flight post messages across WebSocket connections.

## EVM JSON-RPC Limit

- `rpc.hyperliquid.xyz/evm` allows 100 requests per minute. Other providers may offer archive functionality or different limits.

## Address-Based Limits

- Address-based limits apply per user; subaccounts count as separate users.
- The logic allows 1 request per 1 USDC traded cumulatively since address inception, with an initial 10000 request buffer.
- When rate-limited, an address is allowed one request every 10 seconds.
- Cancel limits are `min(limit + 100000, limit * 2)`, so canceling remains possible after hitting default action limits.
- A batched request counts as one request for IP limits but `n` requests for address-based limits.
- Default open order limit is 1000 plus one additional order for every 5M USDC of volume, capped at 5000.

## Priority Fees

- Gossip/read priority is an auction-based mechanism for latency-sensitive data reads.
- Order/write priority currently applies to order actions where every order is IOC and on a perp asset. Priority grouping uses `{"p": 12345}`, interpreted as `p / 100000000.0`.
- The max priority rate is 8 bps (`p = 80000`).
- Cancels are prioritized before immediately executable orders under order priority.

## Common Batched Error Types

Order errors:

- `Tick`: price must be divisible by tick size.
- `MinTradeNtl`: order must have minimum value of $10.
- `MinTradeSpotNtl`: spot order must have minimum value of 10 quote token.
- `PerpMargin`: insufficient margin.
- `ReduceOnly`: reduce-only order would increase position.
- `BadAloPx`: post-only order would immediately match.
- `IocCancel`: IOC order could not immediately match.
- `BadTriggerPx`: invalid TP/SL price.
- `MarketOrderNoLiquidity`: no liquidity for market order.
- Open-interest-cap errors: `PositionIncreaseAtOpenInterestCap`, `PositionFlipAtOpenInterestCap`, `TooAggressiveAtOpenInterestCap`, `OpenInterestIncrease`.
- `InsufficientSpotBalance`: spot balance too low.
- `Oracle`: order price too far from oracle.
- `PerpMaxPosition`: margin tier position limit exceeded.

Cancel errors:

- `MissingOrder`: order was never placed, already canceled, or filled.

Batching caveat: some invalid payloads return a single pre-validation error for the entire batch. Code that maps responses to batched orders/cancels must handle both per-item errors and single whole-payload errors.
