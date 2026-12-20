# How Diya Delights works

## The big picture

```
 Customer's phone                 Netlify                       Firebase (Google)
 ────────────────                 ───────                       ─────────────────
 scans QR ───────────────────►  serves site/index.html
 browser runs the HTML/CSS/JS
 places an order  ─────────────────────────────────────────►  Firestore  saves order #012
                                                                    │  (Security Rules check it)
 Staff laptop (#admin) ◄──── live update ◄───────────────────────────┘
 taps "Ready" ─────────────────────────────────────────────►  Firestore  status = ready
 Customer's screen ◄──── live update: "Your order is ready!" ◄───────┘
```

- **Netlify — the shop building.** Hosts the website file on the internet at `diyadelight.netlify.app` so anyone can open it. It only delivers files; it stores no orders.
- **Firebase — the shared order book.** A ready-made backend run by Google:
  - **Cloud Firestore** — the database. Data lives in *collections* of *documents*. Screens "listen" to it, so changes appear on every device within about a second, without refreshing.
  - **Authentication** — the staff email + password login for the dashboard.
  - **Security Rules** — the guard at the door: what customers may do vs. what only staff may do.

The website file is what connects them: it is **served by Netlify** and **talks to Firebase**.

## Data model (Firestore collections)

| Collection | One document = | Key fields |
|---|---|---|
| `orders` | one order or VR booking | `no`, `kind` (food/vr), `items[]`, `total`, `name`, `phone`, `mode` (pickup/delivery), `place`, `loc`, `fee`, `status`, `ride`, `slotMin`, `date`, `createdAt` |
| `slots` | one booked VR time slot | id = `date_ride_slotMin`, e.g. `2026-10-27_abyss_480` |
| `items` | one menu item / VR ride | `name`, `desc`, `price`, `section` (food/eco/vr), `group`, `soldOut`, `photo`, `mins` |
| `settings` | `main` — stall settings | `open`, `notice`, `upiId`, `sellerWhatsApp`, `instagram`, `vrStart`, `vrEnd`, `vrGap`, `delivery`, `deliveryFee` |
| `feedback` | one feedback | `rating` (1–5), `tags[]`, `text`, `name` |
| `counters` | `orders` — running order number | `n` |

**Order status flow**

| Food (pickup) | Food (delivery) | VR booking |
|---|---|---|
| `new` → `paid` → `ready` → `done` | `new` → `paid` → `ready` ("On the way") → `done` ("Delivered") | `new` → `paid` → `done` |
| any → `cancelled` | any → `cancelled` | any → `cancelled` (frees the slot) |

## Two important techniques

**1. Real-time listeners.** The tracking page calls `watchOrder(id)` and the dashboard calls `watchOrders()`. These use Firestore's `onSnapshot`, which pushes every change to the page. That is why the customer's screen flips to "ready" the moment staff tap the button.

**2. Transactions (no double booking).** Placing an order runs inside one Firestore *transaction*:
1. read the order counter (and, for VR, the slot document),
2. if the slot already exists → stop with "slot taken",
3. otherwise write the new counter, the slot and the order **together**.

Either everything is saved or nothing is, so two people tapping the same VR slot at the same moment can't both get it, and order numbers never repeat.

## Security rules (`firebase/firestore.rules`)

| Collection | Anyone (customers) | Staff login only |
|---|---|---|
| `items`, `settings` | read | write |
| `orders` | create (status must be `new`, total ₹0–10,000); read **one** order by its id (tracking link) | list all, update status, delete |
| `slots` | read, create (a taken slot can't be created twice) | update, delete |
| `feedback` | create (rating 1–5, text ≤ 500 chars) | read, delete |
| `counters` | read, increase by exactly 1 | anything |

The staff login is defined by email inside `isAdmin()`. To add another staff member: create their user in Firebase → Authentication, then add their email to that list and publish the rules.

## Demo mode vs live mode

The code has one set of functions (`placeOrder`, `watchOrder`, `saveItem`, …) with two implementations:

- `makeFirebaseDB()` — used when `CONFIG.firebase` is set and Firebase loads (the live site).
- `makeLocalDB()` — stores everything in the browser's `localStorage`. Used when Firebase isn't configured or can't load (for example, opening the file offline). Dashboard PIN in demo mode: `2580`.

This is a simple form of **abstraction**: the rest of the app doesn't care which one it is talking to.

## Code map — `src/index.source.html`

| Lines (approx.) | Section | What it does |
|---|---|---|
| 13–327 | `<style>` | All styling: colours (CSS variables), cards, animations, dashboard layout |
| 343 | `CONFIG` | Firebase connection details, demo PIN |
| 368 | `DEFAULT_SETTINGS` | UPI ID, WhatsApp, Instagram, VR hours, delivery |
| 384 | `DEFAULT_ITEMS` | The menu, eco products and VR rides |
| 397 | `TEAM` | Names and roles for "Meet the team" |
| 485–537 | `sparkBurst`, `playIntro` | Confetti and the themed section intros |
| 538 | `makeLocalDB()` | Demo-mode storage |
| 586 | `makeFirebaseDB()` | Live storage: Firestore + Auth, transactions, listeners |
| 635 | `S` | App state: cart, form, chosen VR slot, current order, dashboard state |
| 820–868 | `teamSection`, `feedbackSection` | Home-page sections |
| 869–1086 | `V.home`, `V.food`, `V.eco`, `V.cart`, `V.vr`, `V.track`, `V.orders` | Customer pages (each returns HTML) |
| 1087–1219 | `orderCard`, `V.admin`, `adminLive/VR/Menu/Feedback/Settings` | Staff dashboard |
| 1220 | `render()` | Picks the page from the URL `#hash`, draws it, keeps scroll and focus |
| 1336–1471 | `click` / `submit` handlers | What every button does |
| 1472 | `boot()` | Starts the app: connects storage, loads menu and settings, routes |

**Routing:** the part of the URL after `#` decides the page — `#food`, `#vr`, `#eco`, `#cart`, `#track/<orderId>`, `#orders`, `#feedback`, `#about`, `#admin`. Changing it never reloads the page, which makes this a small **single-page app**.

**Rendering:** each page is a function that returns an HTML string from the current state `S`; `render()` puts it on screen. When data changes (a new order, an item sold out), `refresh()` redraws.
