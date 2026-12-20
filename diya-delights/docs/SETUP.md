# Setup and deployment

## Update the live website (most common)

1. Change the code in `src/index.source.html`, or replace a photo in `assets/` (keep the same file name).
2. Build: `python3 tools/build.py` → writes `site/index.html`.
3. Open https://app.netlify.com → project **diyadelight** → **Deploys**.
4. Drag the **`site`** folder onto *"Drag and drop your project folder here"*. Wait for **Published**.

The address `diyadelight.netlify.app` and the QR code stay the same. Every old version is kept under **Deploys** — click one and **Publish deploy** to roll back.

> Don't use app.netlify.com/drop for updates — that creates a new site with a new address, and the printed QR won't point to it.

Simple changes don't need code at all — use the **staff dashboard** (`#admin`): prices, sold out, new items, VR hours, UPI ID, open/closed, announcement banner.

## Set up Firebase from scratch (already done for the live site)

1. https://console.firebase.google.com → **Create a project** (e.g. `diya-delights`). Free *Spark* plan.
2. **Firestore Database → Create database** → Standard edition → location **asia-south1 (Mumbai)** → *Production mode*.
3. **Authentication → Get started → Email/Password → Enable**. Then **Users → Add user** with the staff email and a stall-only password.
4. **Authentication → Settings → Authorised domains → Add domain**: `diyadelight.netlify.app`.
5. **Firestore → Rules**: paste `firebase/firestore.rules`, put the staff email(s) in `isAdmin()`, **Publish**.
6. **Project settings → Your apps → Web (</>) → Register app**. Copy the `firebaseConfig` values into `CONFIG.firebase` in `src/index.source.html`, then build and deploy.
7. Open `#admin`, log in, go to **Menu & prices** and tap **Save default menu** once.

The Firebase web `apiKey` in the code is meant to be public — security comes from the rules and the login, not from hiding that key.

## Add another staff login

1. Firebase → **Authentication → Users → Add user** (email + password).
2. Firebase → **Firestore → Rules** → add the email to the list in `isAdmin()` → **Publish**.
3. Update `firebase/firestore.rules` in this repo to match.

## Regenerate the QR poster

If the website address ever changes, edit `URL` in `tools/make_qr_poster.py`, then:

```
pip install pillow opencv-python numpy
python3 tools/make_qr_poster.py
```

It writes `marketing/qr-poster.pdf`, `qr-poster.png`, `qr-code.png` and checks that the QR scans. (It needs the Lora and Inter fonts — set `LORA_DIR` / `INTER_DIR` if they are elsewhere.)

## Run locally

Double-click `site/index.html`. For editing, VS Code + the **Live Server** extension auto-refreshes on save. The staff login only works on the authorised Netlify domain; locally, the site falls back to demo mode if Firebase can't be reached.
