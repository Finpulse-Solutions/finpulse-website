# Finpulse marketing website

The public website at finpulse.co.uk. It is separate from the Finpulse app (app.finpulse.co.uk, repository `finpulse-v2`), so a change here cannot affect the platform.

- `public/` is the built site. The host serves this folder as a static site. Nothing runs on a server.
- `src/` holds the source: page content in `pages_a.py` and `pages_b.py`, layout, menus and recreated product screens in `lib.py` and `screens_live.py`, styles in `site.css`, behaviour in `site.js`, `live.js` and `hero3d.js`.

To change the site: edit files in `src/`, run `python3 src/build.py`, and commit both `src/` and `public/`. The host publishes automatically when `main` changes.

`python3 src/build.py --preview` writes flat `.html` files with relative links into `preview/`, for a private preview.

Sign-up and sign-in buttons point at the app's own routes: `/sign-up/founder`, `/sign-up/investor` and `/sign-in`. Plan prices and limits on the pricing page must match Admin → Plans in the app.
