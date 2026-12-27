# Graspwell landing page

Static landing page for **Graspwell** (Android, package `com.matrabhed.graspwell`, live on Google Play since 2026-12-24):
an AI reading assistant inside an EPUB and PDF reader, with free read aloud.

**Not published yet.** This folder is a local git repo only. The steps to publish are at the end.

- `index.html`, `styles.css`: the whole page. No build step, no frameworks, no trackers. All paths are relative.
  Fonts come from Google Fonts (Bricolage Grotesque, Figtree, Literata: the app's own fonts).
- `assets/play.js`: the only script. It holds the Google Play link (see below).
- `assets/`: the real app icon (`icon.svg` + PNG sizes), the Play logo, and `og-graspwell.jpg`
  (1200x630 link preview; re-render it from `og-share.html`, the command is in that file).
- `privacy.html`: a copy of `Graspwell/Web/PrivacyPolicy/index.html` (source of truth: `Graspwell/policy/privacy-policy.html`).
  Copy it again when the policy changes, and keep its canonical line and the "Back to Graspwell" link.
- `robots.txt`, `sitemap.xml`: for search engines.
- `tools/faq_jsonld.py`: rebuilds the FAQ data block in `index.html` from the visible FAQ. Run it after any FAQ edit.
- `docs/`: full-page renders at 1280 px (desktop) and 390 px (phone).

## The site address (ONE place)

The public address is a placeholder: `https://graspwell.matrabhed.com/`. It is kept in the file `SITE_URL`.
Search engines need the full address in several files (canonical link, share tags, JSON-LD, robots.txt, sitemap.xml),
so never edit it by hand. Change it everywhere with one command:

```bash
./set-url.sh https://your-final-address/      # must start with https:// and end with /
```

## The Google Play link (ONE place)

`assets/play.js`, the `PLAY_URL` line. Every element with `data-play` gets the link:

`https://play.google.com/store/apps/details?id=com.matrabhed.graspwell&utm_source=site&referrer=utm_source%3Dsite%26utm_medium%3Dlanding`

Both tag formats are there on purpose (`utm_source=` for Play Console, `referrer=` for Analytics in the app).
If a visitor arrives with their own `utm_*` tags (for example `?utm_source=x`), those are passed on in `referrer` instead.
After changing `play.js`, bump `?v=1` on its script tag in `index.html`.
(The plain store address without tags is also in the JSON-LD block in `index.html`, as `installUrl`.)

## Copy rules

- Only say what the app really does: `Graspwell/docs/FEATURE_TRACKER.md`, rows marked ✅ only.
  Left out on purpose: dictionary / translate (not built), stylus palm rejection (not tested), streak extras (v1.1).
- No ratings, no user counts, no "best", no competitor names. (One FAQ question says "Kindle books" because that is
  what people search for; the answer names no brand.)
- No images of living beings, no audio. The art is drawn in HTML and CSS; never use raw app screenshots.
  Each drawing is labelled "Drawing, not a screenshot". The sample AI answers are real ones
  (`Graspwell/PlayStore/story-v2/src/answers.json`); the book lines are from Meditations, George Long translation (public domain).
- Prices: Pro $7.99 a month, $49.99 a year, 7-day free trial on yearly. If they change, update the page text
  (In short, Pricing, FAQ) and the `offers` in the JSON-LD block, then run `python3 tools/faq_jsonld.py`.
- Privacy wording must match `privacy.html` (an AI tap sends the picked passage plus the book's title and author;
  usage statistics and crash reports are always on).

## Publish (owner steps; nothing here is done yet)

1. On GitHub, create a **public** repo, for example `graspwell-landing-page`. Do not add a README there.
2. Push this folder:
   ```bash
   cd ~/PseudoCode/ah/sh/Graspwell/Web/GraspwellSite
   git remote add origin git@github.com:<owner>/graspwell-landing-page.git
   git push -u origin main
   ```
3. Repo → Settings → Pages → Source "Deploy from a branch", branch `main`, folder `/ (root)` → Save.
   After a minute the page is at `https://<owner>.github.io/graspwell-landing-page/`.
4. Pick the final address, then set it:
   - No custom domain: `./set-url.sh https://<owner>.github.io/graspwell-landing-page/`
   - Custom domain `graspwell.matrabhed.com` (optional): at the domain registrar add a CNAME record
     `graspwell` → `<owner>.github.io`; in Settings → Pages type the custom domain, wait for the check,
     tick "Enforce HTTPS". The placeholder already matches, so no `set-url.sh` run is needed.
   Commit and push after `set-url.sh`.
5. Open the page on a phone. Tap "Get it on Google Play" and check it opens the Graspwell listing.
6. Search Console: add the address (matrabhed.com is already verified, so a subdomain is covered by a domain
   property) and submit `sitemap.xml`.
7. Play Console → Store listing → Website: paste the address. The privacy policy URL there can stay as it is,
   or point to `<address>privacy.html`.
8. Test the link preview by pasting the address in a chat app. X caches previews: add `?v=2` to re-fetch.
