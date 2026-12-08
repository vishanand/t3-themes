# Submit a theme to the community gallery

Use the account that matches the JSON author, **vishanand**. Submit each theme separately after reviewing it.

| Theme | Files to copy into the gallery checkout |
| --- | --- |
| Frutiger Horizon | `themes/frutiger-horizon.json` and `themes/frutiger-horizon.webp` |
| Vista Glass | `themes/vista-glass.json` |

1. Run `node scripts/build.mjs` after any source edits and run `scripts/validate.sh` from this collection.
2. In your community-gallery checkout, add the files for one row of the table. Install its dependencies with `npm ci`, then run `npm run validate`, `npx playwright install chromium`, and `npm run check-css`.
3. Review both appearances. The gallery's `npm run dev` serves `/themes/<id>/` with the wireframe fallback if demo assets are absent. Run `bash scripts/fetch-demo-assets.sh` to obtain the published demo.
4. Use the gallery submission page or open a PR from your own gallery fork. Include only the files from that theme's row and use `theme: Frutiger Horizon` or `theme: Vista Glass` as the title.

See the [community guide](https://github.com/SunkenInTime/t3-themes/blob/main/docs/contributing-a-theme.md) and [submission page](https://t3themes.com/submit).

## Reproduce desktop screenshots

With the collection's theme files present in a gallery checkout, install Playwright Chromium and run `bash scripts/fetch-demo-assets.sh`, then `npm run shots`. The gallery captures its real web app with demo data and writes the PNGs to `public/shots/`. Its default screenshot size may differ from this repository's captures.
