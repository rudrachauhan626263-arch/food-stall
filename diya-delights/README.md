# 🪔 Diya Delights

**A mobile ordering website for a one-day college fest stall** — food & mojitos, a VR Arena with bookable ride slots, and handmade eco products. Customers scan a QR code, order or book from their phone, pay by UPI and watch their order status update live, while the stall team runs everything from a staff dashboard.

**Live site:** https://diyadelight.netlify.app  ·  **Staff dashboard:** https://diyadelight.netlify.app/#admin  ·  **Instagram:** [@diya_delight_](https://www.instagram.com/diya_delight_/)

<p>
  <img src="docs/screenshots/01-home.jpg" width="190" alt="Home page">
  <img src="docs/screenshots/02-food.jpg" width="190" alt="Food and drinks menu">
  <img src="docs/screenshots/03-vr.jpg" width="190" alt="VR Arena booking">
  <img src="docs/screenshots/06-tracking.jpg" width="190" alt="Live order tracking">
</p>
<img src="docs/screenshots/07-dashboard.jpg" width="770" alt="Staff dashboard">

---

## Features

**For customers**
- 🍽️ **Food & Drinks** — Veg Cheese Sandwich, Pani Puri and three mojitos, with photos, cart and live total
- 🥽 **VR Arena** — three rides (Abyss Dive, Blood Moon Manor, Raptor Valley) with 10-minute time slots, 8 AM–4 PM; a booked slot is locked for everyone else
- 🌿 **Eco Products** — Earth Essence Scrub and Candle
- 🏪 **Pick up at the stall** or 🛵 **delivery on campus** (office, classroom, library…)
- 💳 **UPI payment** — one-tap "Pay with UPI app" (amount pre-filled) or save/scan the PhonePe QR
- 📍 **Live order tracking** — Placed → Paid → Ready / On the way → Collected / Delivered, with sound, vibration and confetti when it's ready
- ⭐ **Feedback form** with star rating, optionally sent on WhatsApp
- 👥 **Meet the team** section, ☰ menu, Instagram link, themed animations

**For the stall team (`#admin`)**
- 🔔 Live orders with a sound for each new one; Mark paid / Ready / Collected / Cancel
- 🗓️ VR schedule by ride and time
- ✏️ Menu & prices editor with **Sold out** switches — changes appear on every phone instantly
- 📊 Today's sales, pending payments, feedback ratings
- ⚙️ Settings: stall open/closed, announcement banner, UPI ID, VR hours, delivery on/off and charge

## Tech stack

| Part | Technology |
|---|---|
| Website | **HTML, CSS, JavaScript** — one self-contained page, no framework |
| Hosting | **Netlify** (static hosting, HTTPS) |
| Database & live updates | **Firebase Cloud Firestore** (Mumbai region) |
| Staff login | **Firebase Authentication** (email + password) |
| Access control | **Firestore Security Rules** |
| Tooling | **Python** (build script, QR poster generator) |

Read [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for how Netlify and Firebase work together.

## Project structure

```
diya-delights/
├── README.md                 ← you are here
├── src/
│   └── index.source.html     ← the readable code (HTML + CSS + JS), photos as placeholders
├── assets/
│   ├── team/                 ← 18 team photos (cropped)
│   ├── menu/                 ← food, drinks, eco and VR ride photos
│   └── payment/              ← PhonePe UPI QR
├── site/
│   └── index.html            ← the built, deployable website (upload this folder to Netlify)
├── firebase/
│   └── firestore.rules       ← database security rules
├── marketing/
│   ├── qr-poster.pdf         ← printable A5 stall poster
│   ├── qr-poster.png
│   └── qr-code.png
├── tools/
│   ├── build.py              ← src + assets  →  site/index.html
│   └── make_qr_poster.py     ← regenerates the QR poster
└── docs/
    ├── ARCHITECTURE.md       ← how it works (Netlify, Firebase, data, code map)
    ├── SETUP.md              ← set up Firebase + Netlify from scratch, deploy updates
    ├── STAFF-GUIDE.md        ← how the team uses the dashboard on fest day
    ├── PROJECT-JOURNEY.md    ← how the project was built, step by step
    └── screenshots/
```

## Quick start

**Just look at it:** open `site/index.html` in any browser (double-click). Without the live Firebase connection it runs in *demo mode* — everything works, but orders stay on that one device.

**Edit and rebuild:**
1. Edit `src/index.source.html` (code) or replace a photo in `assets/`.
2. Run `python3 tools/build.py` → writes `site/index.html`.
3. Deploy: Netlify → project **diyadelight** → **Deploys** → drag in the `site` folder.

Full steps, including setting up Firebase from scratch, are in [docs/SETUP.md](docs/SETUP.md).

## Team

| Role | Name |
|---|---|
| Mentor | Gayatri Nikalje |
| Team Leader | Siddhi More |
| Vice Leader | Aditya Mhaske |
| Website & Social Media | Mayur Narsale |
| Video Editor | Sumedh |
| Finance | Prachi Pande |
| Assistant & Marketing | Pankaj Nagre |
| Pitcher | Sakshi |
| Decorator | Vaibhavi |
| Food & Drinks crew | Shrushti (Stall Leader), Shradha, Akanksha, Priyanka |
| VR Arena crew | Prathmesh, Virendra, Prithviraj |
| Eco Products crew | Sneha Pal, Priya |

Website built by **Rudra Pratap Singh Chauhan** with Mayur Narsale, with help from Claude (Anthropic). Some menu and VR photos are from [Unsplash](https://unsplash.com) (free Unsplash License); the candle photo is the team's own.

---

> **Privacy note:** this project contains team members' photos and names, a UPI ID, a phone number and the staff login email. Keep the repository **private**, or get everyone's OK before making it public.
