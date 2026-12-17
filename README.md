# Nature's Cafe Ordering App

A live-ordering web application for Nature's Cafe, Mopka. Built with Firebase Firestore for real-time order tracking and optimized for a warm, botanical user experience.

## Features
- Real-time order status tracking with a 4-stage visual timeline.
- Dynamic menu filtering.
- Optimized, high-performance image delivery using WebP.

## Development
- Uses vanilla JavaScript (ES modules) with Firebase JS SDK v10.12.2.
- Images are processed via Node.js + Sharp.

### Scripts
- `npm run images`: Optimizes images in `source-images/` to `public/img/menu`.
- `npm run verify`: Verifies the integrity of the image assets against the menu manifest.

## Before you deploy
- Edit `firestore.rules` and replace `owner@example.com` / `staff@example.com` with the real staff emails (the same ones created in Firebase Authentication). Until then the staff page shows "No access".
- `firebase deploy` publishes only `public/`. Original photos live in `source-images/` and are not published.

## Order status
The database values stay `New`, `Preparing`, `Ready`, `Served`. Customers see them as Order placed, Preparing, Ready, Delivered.

## Food images
The 79 menu images are original illustrations. Regenerate them with `python3 scripts/make_illustrations.py`, then run `npm install` and `npm run images` to create the WebP files. Any item can use a real photo instead: put `<slug>.jpg` in `source-images/` and remove its `.svg`.

## Theme
Soft white: background `#F9F8F5`, cards `#FEFDFB`, borders `#E8E2D4`, text `#1C281E`, accent forest green `#24492f`. Edit `public/assets/system-theme.css` to change it.

## Menu format
Each line in `const D=` (top of `public/index.html`) is `Name|price|type|image URL`.
- `type` is `v` (veg), `n` (non-veg) or empty.
- The image URL is used exactly as written, so it can be a file in this project (`img/menu/paneer-65-320.webp`) or a full web address (`https://...`). If the URL ends in `-320.webp`, the item popup loads the `-800.webp` version; any other URL is used as is.
