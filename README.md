# CipherVibe Foundry — official book companion portal

This ready-to-publish GitHub repository contains an accessible, static GitHub Pages website (`docs/`), an offline educational Python companion application (`companion/cyberguard-junior/`), and the example specification documents (`companion/specifications/`). The no-registration ZIP is in `docs/downloads/`.

## Publish
1. Create a **public** GitHub repository named `ciphervibe-foundry` under your own GitHub account.
2. Upload the **contents** of this starter folder (not the ZIP as a single file). Commit them to `main`.
3. Repository → **Settings → Pages → Build and deployment** → Source: `Deploy from a branch`; Branch: `main`; Folder: `/docs`; Save.
4. Open `https://YOUR-USERNAME.github.io/ciphervibe-foundry/` and verify all links.
5. Optionally add a custom domain in Settings → Pages, update the domain's DNS, verify ownership and enable **Enforce HTTPS** when available. Do not add a `CNAME` until you own and configure the domain.
6. Replace the print-book placeholder with the final, working permanent `/downloads` page URL and regenerate the QR code before final KDP publication.

**Recommended permanent book URL:** `https://YOUR-USERNAME.github.io/ciphervibe-foundry/downloads/`. This page is included and remains a stable landing page when ZIP versions change. The ZIP is available directly at `/downloads/CipherVibe-Foundry-Book-Companion-v1.0.0.zip`.

## Versioning plan
- `v1.0.0-book-first-edition` = printed-book-compatible snapshot, never silently rewrite it.
- Later `v1.0.1` = corrections with release notes. Keep older version links accessible.
- Recommended: create a GitHub Release per version and attach matching ZIP + `SHA256SUMS.txt` for an archive independent of the current Pages site.
- `docs/downloads/` provides registration-free browser downloads even before GitHub Releases are configured.

## Safety / privacy
No registration, cookies, analytics, forms, remote APIs or login. The site contains only local static files. Check the code, license, and fictional test data before public launch. Never publish real logs, credentials, tokens, or actual personal information.

## Testing
`cd companion/cyberguard-junior && python -m unittest discover -s tests -v`

See `PUBLISHING_CHECKLIST.md` and `LICENSE-NOTE.md` before launch.
