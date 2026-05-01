# REST Endpoints

Source pages:

- https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint.md
- https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint/perpetuals.md
- https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint/spot.md
- https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/exchange-endpoint.md

Use `Content-Type: application/json`.

## `POST /info`

`/info` fetches exchange and user data. Request bodies are selected by `type`.

General notes:

- Time range responses return at most 500 elements or distinct blocks. Paginate by using the last returned timestamp as the next `startTime`.
- Perp `coin` is the name from `meta`.
- Spot `coin` is `PURR/USDC` for PURR and `@{index}` for other spot pairs from `spotMeta.universe`.
- Query account data with the actual account address, not an API wallet address.

General info types:

| type | Purpose | Important fields |
| --- | --- | --- |
| `allMids` | Retrieve mids for all coins. | optional `dex` |
| `openOrders` | User open orders. | `user`, optional `dex` |
| `frontendOpenOrders` | Open orders with frontend fields. | `user`, optional `dex` |
| `userFills` | Up to 2000 most recent fills. | `user`, optional `aggregateByTime` |
| `userFillsByTime` | Fills by time; at most 2000 per response and only 10000 most recent fills are available. | `user`, `startTime`, optional `endTime`, `aggregateByTime` |
| `userRateLimit` | User rate limit state. | `user` |
| `orderStatus` | Query order by `oid` or `cloid`. | `user`, `oid` |
| `l2Book` | Order book snapshot. | `coin`; optional aggregation fields in docs |
| `candleSnapshot` | Historical candles. | `coin`, interval, time range |
| `maxBuilderFee` | Check builder fee approval. | user/builder fields in docs |
| `historicalOrders` | Historical orders. | `user` |
| `userTwapSliceFills` | TWAP slice fills. | `user` |
| `subAccounts` | User subaccounts. | `user` |
| `vaultDetails` | Vault details. | `vaultAddress`, optional `user` |
| `userVaultEquities` | User vault deposits. | `user` |
| `userRole` | User role. | `user` |
| `portfolio` | User portfolio. | `user` |
| `referral` | User referral information. | `user` |
| `userFees` | User fees. | `user` |
| `delegations` | Staking delegations. | `user` |
| `delegatorSummary` | Staking summary. | `user` |
| `delegatorHistory` | Staking history. | `user` |
| `delegatorRewards` | Staking rewards. | `user` |
| `userDexAbstraction` | HIP-3 DEX abstraction state. | `user` |
| `userAbstraction` | User abstraction state. | `user` |
| `alignedQuoteTokenInfo` | Aligned quote token status. | `token` |
| `borrowLendUserState` | Borrow/lend user state. | `user` |
| `borrowLendReserveState` | Borrow/lend reserve state. | `token` |
| `allBorrowLendReserveStates` | All borrow/lend reserve states. | none |
| `approvedBuilders` | Approved builders for user. | `user` |

Perpetual-specific info types:

| type | Purpose | Important fields |
| --- | --- | --- |
| `perpDexs` | Retrieve all perpetual DEXs. | none |
| `meta` | Perp metadata and margin tables. | optional `dex` |
| `metaAndAssetCtxs` | Perp metadata plus asset contexts. | optional `dex` |
| `clearinghouseState` | User perp account summary. | `user`, optional `dex` |
| `userFunding` | User funding history. | `user`, `startTime`, optional `endTime` |
| `userNonFundingLedgerUpdates` | Non-funding ledger updates. | `user`, `startTime`, optional `endTime` |
| `fundingHistory` | Historical funding rates. | `coin`, `startTime`, optional `endTime` |
| `predictedFundings` | Predicted funding rates across venues. | none |
| `perpsAtOpenInterestCap` | Perps at open interest caps. | optional `dex` |
| `perpDeployAuctionStatus` | Perp deploy auction information. | none |
| `activeAssetData` | User active asset data. | `user`, `coin` |
| `perpDexLimits` | Builder-deployed perp market limits. | `dex` |
| `perpDexStatus` | Perp market status. | `dex` |
| `allPerpMetas` | All perp metadata. | none |
| `perpAnnotation` | Perp annotation. | `coin` |
| `perpCategories` | Perp categories. | none |
| `perpConciseAnnotations` | Concise perp annotations. | none |

Spot-specific info types:

| type | Purpose | Important fields |
| --- | --- | --- |
| `spotMeta` | Spot metadata. | none |
| `spotMetaAndAssetCtxs` | Spot metadata plus asset contexts. | none |
| `spotClearinghouseState` | User token balances. | `user` |
| `spotDeployState` | Spot deploy auction information. | none |
| `spotPairDeployAuctionStatus` | Spot pair deploy auction information. | none |
| `tokenDetails` | Token information. | token identifier from docs |
| `outcomeMeta` | Outcome metadata; testnet only. | none |

## `POST /exchange`

`/exchange` sends signed actions to the Hyperliquid chain. Top-level request bodies normally contain:

- `action`: action object with `type`.
- `nonce`: current millisecond timestamp, unique per signer.
- `signature`: signature object.
- `vaultAddress`: optional for trading on behalf of a vault or subaccount.
- `expiresAfter`: optional millisecond timestamp. Requests with `expiresAfter` incur higher rate-limit weight.

Common trading actions:

| action.type | Purpose | Key fields |
| --- | --- | --- |
| `order` | Place one or more orders. | `orders[]` with `a` asset, `b` isBuy, `p` price string, `s` size string, `r` reduceOnly, `t` order type, optional `c` cloid; `grouping`; optional `builder` |
| `cancel` | Cancel by order ID. | `cancels[]` with `a` asset, `o` oid |
| `cancelByCloid` | Cancel by client order ID. | `cancels[]` with `asset`, `cloid` |
| `scheduleCancel` | Dead man's switch. | optional `time` |
| `modify` | Modify one order. | `oid` or cloid plus replacement `order` |
| `batchModify` | Modify multiple orders. | `modifies[]` |
| `updateLeverage` | Update leverage. | asset/leverage parameters in docs |
| `updateIsolatedMargin` | Update isolated margin. | asset and margin delta parameters in docs |
| `twapOrder` | Place TWAP. | `twap` with `a`, `b`, `s`, `r`, `m` minutes, `t` randomize |
| `twapCancel` | Cancel TWAP. | `a` asset, `t` twap id |
| `noop` | Invalidate pending nonce cheaply. | no additional fields |

Transfer, staking, vault, and wallet actions:

| action.type | Purpose |
| --- | --- |
| `usdSend` | Core USDC transfer. |
| `spotSend` | Core spot transfer. |
| `withdraw3` | Initiate withdrawal. |
| `usdClassTransfer` | Transfer between spot and perp accounts. |
| `cDeposit` | Deposit into staking. |
| `cWithdraw` | Withdraw from staking. |
| `tokenDelegate` | Delegate or undelegate stake. |
| `vaultTransfer` | Deposit to or withdraw from a vault. |
| `approveAgent` | Approve an API wallet. |
| `approveBuilderFee` | Approve a builder fee. |
| `claimRewards` | Claim rewards. |

Advanced and newer action families include asset send, agent asset send, EVM send with data, HIP-3 DEX abstraction, user abstraction, validator risk-free-rate vote, backstop liquidator transfers, deploy actions, Bridge2, HIP-1/HIP-2 deployment, and HIP-3 deployer actions. Query the official docs for exact field names before implementing these.

## Order Payload Reminders

- `a` is asset ID.
- `b` is buy boolean.
- `p` and `s` are strings.
- `r` is reduce-only boolean.
- Limit order `t` uses `{ "limit": { "tif": "Alo" | "Ioc" | "Gtc" } }`.
- Trigger order `t` uses `{ "trigger": { "isMarket": bool, "triggerPx": string, "tpsl": "tp" | "sl" } }`.
- Optional builder fee uses `builder: { "b": "<builder address>", "f": <tenths of a basis point> }`.
