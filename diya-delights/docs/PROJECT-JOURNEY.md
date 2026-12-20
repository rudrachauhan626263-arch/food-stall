# Project journey

How Diya Delights went from an idea to a live ordering system in one week (20–27 October 2026).

## Day 1 — Idea and planning (20 Oct)
- Brief: a college fest stall with three parts — **food**, a **VR game**, and **eco-friendly products**. Visitors scan a QR, choose items, pay the stall owner directly.
- Decisions:
  - **No bank integration** — UPI payment links and the stall's own QR are enough.
  - **SMS was dropped** — Indian SMS needs a paid provider and DLT registration. **WhatsApp** was used instead (order message to the stall's number).
  - **No OTP login for customers** — name + phone at checkout is faster in a queue.
- Designed the screens first on a design canvas: home page with the three options, food menu with cart, VR ride and slot picker, eco products, checkout.

## Day 1–2 — First working website
- Built the real site as **one HTML file** (HTML + CSS + JavaScript): menu, cart, VR booking, UPI pay button, WhatsApp order message.
- Hosted on **Netlify**; made a printable **QR poster**.
- Added the Instagram link and the **Meet the team** section (18 members; photos cropped into matching circles, stall crews grouped as collages).

## Day 5 — Advanced version (25 Oct)
- **Stall dashboard** (`#admin`): live orders, VR schedule, menu & price editor, settings.
- **Live order tracking** for customers: Placed → Paid → Ready → Collected.
- **VR slot locking** so a slot can't be booked twice.
- Premium look: flickering diya, page transitions, confetti.
- Built a **demo mode** (browser storage) so everything could be tested before the database existed.

## Day 6 — Final features (26 Oct)
- Menu change: Mini Pizza and Bhel Puri removed, **Pani Puri** added.
- **☰ menu**, **feedback form** with star ratings, Feedback tab in the dashboard.
- Themed **section intros** (steam for food, warp rings for VR, falling leaves for eco).
- **Payment QR** on the order screen — the UPI ID was read from the PhonePe QR to make a one-tap "Pay with UPI app" button.
- Back-swipe fixed so going back after ordering doesn't land on an empty cart.
- **Photos** for every menu item and VR ride, built into the file so they always load.

## Day 7 — Going live (27 Oct, fest day)
- **Pickup or campus delivery** at checkout, with location (office, classroom, library…).
- Feedback can also be sent on **WhatsApp**.
- Keychain replaced by the **Earth Essence Candle**; Instagram updated to @diya_delight_; "One day only"; VR hours 8 AM–4 PM.
- **Firebase connected**: Firestore database (Mumbai), staff email/password login, security rules.
- Found the original Netlify site had expired; moved to **diyadelight.netlify.app** and remade the QR poster.
- **Bug found in testing:** after one menu item was edited before the full menu was saved, the database held only that item, so other items and the VR rides vanished. Fixed by saving the full menu, plus a safeguard in the code (the full menu is saved first before any single item is changed).
- Tested end to end with two phones ordering and a laptop running the dashboard.

## What could come next
- Automatic payment confirmation through a payment gateway (Razorpay, Cashfree).
- Automatic WhatsApp notifications through the WhatsApp Business API.
- Split the single file into separate HTML / CSS / JS files, or move to a framework (React, Vue).
- Real photos of the actual food and products.
