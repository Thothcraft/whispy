# `PlanStorefront.swift`

<small>`MainWindow/Pages/Settings/Storefront/PlanStorefront.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/Settings/Storefront/PlanStorefront.swift)</small>

## struct `PlanStorefront : Equatable`

Ladder-v1 plans presentation (`GET /v2/payments/plans`, schema 2).

The backend owns rank, recommendation, every plan string, prices and entitlements
(`backend/docs/storefront-contract.md`). This type decodes the generated wire DTOs
defensively and decides whether a rendered price may start a purchase. It mirrors the
mobile model (`app/lib/models/plan_storefront.dart`) and the web module
(`web/app/src/lib/planStorefront.ts`); all three run the backend goldens.

## enum `Action : String, Equatable`

## enum `Interval : String, Equatable`

## enum `CheckoutDecision : Equatable`

## enum `Trigger : String`

## struct `Price : Equatable`

## struct `Tier : Equatable, Identifiable`

### `price(for interval: Interval)`

## struct `Current : Equatable`

## struct `Usage : Equatable`

## enum `Kind : String, Equatable`

## enum `DecodeError : Error`

### `checkoutDecision(tier: Tier, price: Price, livePlanId: String? = nil)`

The single checkout boundary for rendering and every click. Paid subscribers may move
up the ladder; the only same-tier purchase is monthly to yearly from a monthly price.
Legacy prices, off-ladder plans and unknown plan ids never check out, except that a
retired plan may switch to Omi Pro. While a cancellation is scheduled the only
purchase is resubscribing on the current price.

### `actionLabel(tier: Tier, price: Price, livePlanId: String? = nil)`

The backend's words for one price's button; a price label replaces the tier label.

### `offeredPrice(_ tier: Tier, interval: Interval)`

The selected interval's price; a single-price card shows it on either chip.

### `shouldGate(_ feature: Trigger, livePlanId: String? = nil)`

Pro gates apply only below Pro on the ladder and only when the backend lists them.

## enum `PlanStorefrontGate`

## extension `APIClient`

### `getStorefront(source: String, trigger: PlanStorefront.Trigger? = nil)`

Throws on any failure so the section shows its error state; there is no fallback catalog.
