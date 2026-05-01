# WebSocket

Source pages:

- https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/websocket.md
- https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/websocket/subscriptions.md
- https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/websocket/post-requests.md
- https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/websocket/timeouts-and-heartbeats.md

## Connect

- Mainnet: `wss://api.hyperliquid.xyz/ws`
- Testnet: `wss://api.hyperliquid-testnet.xyz/ws`

Subscribe with:

```json
{
  "method": "subscribe",
  "subscription": { "type": "trades", "coin": "SOL" }
}
```

Unsubscribe with the same subscription object and `method: "unsubscribe"`.

Handle server-side disconnects and reconnect gracefully. Snapshot acks on reconnect contain missed data for relevant time-series feeds; otherwise query the matching `/info` endpoint.

## Subscription Types

| type | Purpose | Key fields |
| --- | --- | --- |
| `allMids` | All mid prices. | optional `dex` |
| `notification` | User notifications. | `user` |
| `webData3` | Frontend-style aggregate user data. | `user` |
| `twapStates` | TWAP states. | `user`, optional `dex` |
| `clearinghouseState` | Perp account state. | `user`, optional `dex` |
| `openOrders` | Open orders. | `user`, optional `dex` |
| `candle` | Candle updates. | `coin`, `interval` |
| `l2Book` | L2 book updates. | `coin`, optional `nSigFigs`, `mantissa` |
| `trades` | Trade updates. | `coin` |
| `orderUpdates` | User order updates. | `user` |
| `userEvents` | Fills, funding, liquidations, non-user cancels. | `user`; channel is `user` |
| `userFills` | User fills snapshot then stream. | `user`, optional `aggregateByTime` |
| `userFundings` | Funding snapshot then hourly stream. | `user` |
| `userNonFundingLedgerUpdates` | Ledger updates excluding funding. | `user` |
| `activeAssetCtx` | Asset context. | `coin` |
| `activeAssetData` | User active perp asset data. | `user`, `coin` |
| `userTwapSliceFills` | TWAP slice fills. | `user` |
| `userTwapHistory` | TWAP history. | `user` |
| `bbo` | Best bid/offer changes. | `coin` |
| `spotState` | Spot state. | `user`, optional `isPortfolioMargin` |
| `allDexsClearinghouseState` | Clearinghouse state across all DEXs. | `user` |
| `allDexsAssetCtxs` | Asset contexts across all DEXs. | none |

Supported candle intervals: `1m`, `3m`, `5m`, `15m`, `30m`, `1h`, `2h`, `4h`, `8h`, `12h`, `1d`, `3d`, `1w`, `1M`.

For streaming user endpoints, first messages can have `isSnapshot: true`; later updates use `isSnapshot: false`.

## Posting Requests Over WebSocket

Send:

```json
{
  "method": "post",
  "id": 123,
  "request": {
    "type": "info",
    "payload": { "type": "allMids" }
  }
}
```

Use request type `info` for `/info` payloads and `action` for signed exchange actions. Responses include the same `id`; use it to correlate asynchronous replies.

## Heartbeats

The server may disconnect idle or long-lived connections. Implement ping/pong or periodic requests according to the official timeout page and reconnect with backfill logic.
