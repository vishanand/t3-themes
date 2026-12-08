# T3 Themes

Expressive, nostalgic interface design for modern AI coding tools. This independent, unofficial collection explores two paths through the glossy desktop era, with light and dark appearances for each theme.

## Frutiger Horizon

A speculative Frutiger Aero interface for an ocean observatory. Sunlit pearl panels hang above refracted waterlines, bubble highlights and a lime horizon. At night, the same terrain drops into deep blue, with sea-green seams and illuminated glass. A bright gel send button and a lime active session carry the day palette into the controls.

**Downloads** · [Frutiger Horizon JSON](themes/frutiger-horizon.json?raw=1) · [Original WebP wallpaper](themes/frutiger-horizon.webp?raw=1)

### Daylight

![Frutiger Horizon light in T3 Code, with pearl message cards and a bright aquatic backdrop](screenshots/frutiger-horizon-light.png)

### After dark

![Frutiger Horizon dark in T3 Code, with sea-green highlights over deep blue water](screenshots/frutiger-horizon-dark.png)

## Vista Glass

An interpretation of 2006–2009 Aero, including Explorer’s cool silver toolbars and the darker glass of the Vista taskbar and Windows Media Player 11. Hard gloss breaks, fine inner bevels and diagonal reflections frame the workspace. It uses locally available fonts, with Segoe UI first in the stack.

**Download** · [Vista Glass JSON](themes/vista-glass.json?raw=1)

### Silver

![Vista Glass light in T3 Code, with beveled silver-and-blue surfaces](screenshots/vista-glass-light.png)

### Smoked glass

![Vista Glass dark in T3 Code, with graphite and blue beveled surfaces](screenshots/vista-glass-dark.png)

## Install in T3 Code

Use a web or desktop build that supports theme custom CSS. In current T3 Code, open **Settings → Appearance → Create theme** and use the import action to import the JSON. Some versions put the import action under **Settings → Themes**. Choose the theme's light or dark preview and set the appearance to Light, Dark or System. Vista Glass is complete with the JSON alone.

For Frutiger Horizon’s illustrated background, save **both** matching files in `~/.t3/userdata/themes/` on the T3 Code server, or `themes/` under its custom state directory. Keep both filenames intact. Select the published theme in **Settings → Appearance**, or use `t3 theme set frutiger-horizon` on that server. The standalone JSON import uses the built-in gradient fallback. Hosted `app.t3.codes` and remote connections do not apply server-published environment themes. [T3 Code appearance documentation](https://github.com/pingdotgg/t3code/blob/main/docs/user/appearance.md)

## Develop and validate

- Edit the full light and dark palettes in `src/<id>/palette.json` and scoped styles in `src/<id>/theme.css`.
- Run `node scripts/build.mjs` with Node.js 24 to regenerate the distributable JSON files in `themes/`. Add new themes by creating another source directory with the two files.
- Run `scripts/validate.sh` to check build drift and run the pinned community parser and browser CSS guard. It uses Git, npm and Playwright Chromium. The normal Playwright Linux browser dependencies are required.
- Horizon's wallpaper is checked in. To regenerate it, run `python src/frutiger-horizon/artwork.py` with Pillow and NumPy installed.

The screenshots are captures from the community gallery's real T3 Code demo. The themes use ThemeFile v1, with both variants embedded in each distribution. See the [manual submission checklist](docs/community-submissions.md) for the exact files to copy.

Thanks to the [T3 Code project](https://github.com/pingdotgg/t3code) and the [community theme gallery](https://github.com/SunkenInTime/t3-themes) for their theme engine, documented format, validators and demo.

[MIT License](LICENSE)
