# Paperleaf website

Public site for Paperleaf, the publisher brand for all of the owner's iOS apps (see `../README.md`). Live at https://paperleafapps.com, hosted free on GitHub Pages from the public repo `moizsaeed97-coder/paperleaf-site` (branch `main`, root folder). Domain registered at Cloudflare (DNS there). Support email `support@paperleafapps.com`, forwarded by Cloudflare Email Routing to the Paperleaf Gmail.

## How it's built
- Edit page bodies in `pages/` (a small `title:` / `description:` header, then `---`, then HTML). `{EMAIL}` and `{up}` (relative path to the root) are filled in.
- Run `python3 tools/build.py`: it wraps each page in the shared header and footer and writes it to the same path at the root. Commit both `pages/` and the built files.
- Styles in `assets/style.css`: Porcelain `#FAF8F5`, white cards, warm brown text `#3D2E1F`, violet accent `#9B6FD1`, light and dark. Fraunces softened (SOFT 100, WONK 1) is self-hosted from `assets/Fraunces.ttf` (SIL Open Font License) so the site loads nothing from third parties.
- `CNAME` holds the custom domain. Don't delete it.

## Pages and who links to them
- `/privacy.html`, `/support.html`, `/terms.html`: shared for all apps.
- `/bloom/privacy.html`, `/bloom/support.html`: Bloom's App Store privacy and support URLs, and `AppLinks.privacy` in the app.
- `/rankwise/privacy.html`, `/rankwise/support.html`: Rankwise's App Store privacy and support URLs.
- `/acorn/index.html` (landing page with screenshots), `/acorn/privacy.html`, `/acorn/support.html`: Acorn's pages. The app's paywall links to `/acorn/privacy.html`. Landing-page styles are `.hero` and `.shots` in `style.css`.
- `/leaflet/privacy.html`, `/leaflet/support.html`: Leaflet's App Store privacy and support URLs; the app's paywall links to the privacy page and Settings → Help to the support page.
- `/hoku/privacy.html`, `/hoku/support.html`: Hoku's App Store privacy and support URLs (live 2026-12-09). Home card since 2026-12-21 (App Store id6845068829).
- `/retrunome/privacy.html`, `/retrunome/support.html`: Retrunome's App Store privacy and support URLs; the app links to both from Sound and feel → Help. Home card still to add once it has an App Store link.
- `/leaflet/content/v1/`: Leaflet's signed content feed (`manifest.json`, `manifest.sig` and the content JSON files). The app checks it once a day. Never edit these files by hand: the signature would break and phones would ignore the update. Regenerate them in the Leaflet repo with `swift Tools/PublishContent.swift publish`, then copy `build/content-publish/v1/*` here, commit and push.
- A new app gets its own folder plus a card on `index.html`. Change the "Coming soon" pill to its App Store link once it's live.

## Rules
- Never change a URL an app or store listing already uses; add pages instead. Moving a page breaks shipped apps.
- Keep the site free of analytics, cookies and third-party scripts: the privacy page promises that.
- Commit and push after each change; GitHub Pages republishes within a minute or two.
