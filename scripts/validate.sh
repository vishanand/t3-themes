#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
gallery_ref=7a1b20253ca5b58181262793fefe4678c9600b58
scratch="$(mktemp -d)"
trap 'rm -rf "$scratch"' EXIT

node "$root/scripts/build.mjs" --check
git -C "$scratch" init --quiet
git -C "$scratch" fetch --quiet --depth=1 https://github.com/SunkenInTime/t3-themes.git "$gallery_ref"
git -C "$scratch" checkout --quiet FETCH_HEAD

# Run the gallery's own parser and browser guard on this collection in isolation.
mv "$scratch/themes" "$scratch/gallery-themes"
cp -R "$root/themes" "$scratch/themes"
cd "$scratch"
npm ci --no-audit --no-fund
npm run validate
npx playwright install chromium
npm run check-css
