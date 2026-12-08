# T3 Themes

Expressive, nostalgic interface design for modern AI coding tools. This independent, unofficial collection explores three paths through the glossy desktop era, with light and dark appearances for each theme.

## Frutiger Horizon

A speculative Frutiger Aero interface for an ocean observatory. Sunlit pearl panels hang above refracted waterlines, bubble highlights and a lime horizon. At night, the same terrain drops into deep blue, with sea-green seams and illuminated glass. A bright gel send button and a lime active session carry the day palette into the controls.

**Downloads** · [Frutiger Horizon JSON](themes/frutiger-horizon.json?raw=1) · [Original WebP wallpaper](themes/frutiger-horizon.webp?raw=1)

### Daylight

![Frutiger Horizon light in T3 Code, with pearl message cards and a bright aquatic backdrop](screenshots/frutiger-horizon-light.png)

### After dark

![Frutiger Horizon dark in T3 Code, with sea-green highlights over deep blue water](screenshots/frutiger-horizon-dark.png)

## Slate Reflection

The original **Vista Glass** design, renamed. Cool silver, graphite, small bevels and diagonal reflections give the workspace a restrained metallic finish.

**Download** · [Slate Reflection JSON](themes/slate-reflection.json?raw=1)

### Silver

![Slate Reflection light with beveled silver-and-blue surfaces](screenshots/slate-reflection-light.png)

### Graphite

![Slate Reflection dark with graphite and blue beveled surfaces](screenshots/slate-reflection-dark.png)

If you installed Vista Glass previously, install Slate Reflection as a new theme and select it. Keep or remove the older installation as you prefer.

## Aero Aurora

The working panes and glossy toolbars of Vista-era Windows Live meet Office 2007’s blue command strips and amber highlights. Light mode pairs a blue-gray workspace with white conversation panels and a ruled thread list. Dark mode keeps the same layout in graphite and steel blue. [Windows Live Messenger](https://en.wikipedia.org/wiki/File:Windows-Live-Messenger-80-236x300.png) · [Windows Live Writer](https://en.wikipedia.org/wiki/File:WLWriter.jpg) · [Office 2007 command ribbon](https://en.wikipedia.org/wiki/File:Office2007ribbon.png)

**Download** · [Aero Aurora JSON](themes/aero-aurora.json?raw=1)

### Office blue

![Aero Aurora light in the T3 Code demo](screenshots/aero-aurora-light.png)

### Graphite blue

![Aero Aurora dark in the T3 Code demo](screenshots/aero-aurora-dark.png)

## Install in T3 Code

Use a web or desktop build that supports theme custom CSS. In current T3 Code, open **Settings → Appearance → Create theme** and use the import action to import the JSON. Some versions put the import action under **Settings → Themes**. Choose the theme's light or dark preview and set the appearance to Light, Dark or System. Slate Reflection and Aero Aurora are each complete with the JSON alone.

For Frutiger Horizon’s illustrated background, save **both** matching files in `~/.t3/userdata/themes/` on the T3 Code server, or `themes/` under its custom state directory. Keep both filenames intact. Select the published theme in **Settings → Appearance**, or use `t3 theme set frutiger-horizon` on that server. The standalone JSON import uses the built-in gradient fallback. Hosted `app.t3.codes` and remote connections do not apply server-published environment themes. [T3 Code appearance documentation](https://github.com/pingdotgg/t3code/blob/main/docs/user/appearance.md)

### Native window decorations on KDE

T3 Code desktop currently asks Electron to hide the Linux window title bar and draw its own window controls through Window Controls Overlay. Theme CSS only styles the app's web content, so it cannot switch those controls to KDE's window decoration. [T3 Code desktop window source](https://github.com/pingdotgg/t3code/blob/2e964169227b07126050cf7525df03bef6c30e42/apps/desktop/src/window/DesktopWindow.ts#L336-L357)

For KDE's title bar and buttons, run `t3` and use the web client in a normal browser window configured to use system title bars and borders. Getting KDE decorations in the Electron app itself would require a native-frame option in T3 Code or a custom desktop build. [T3 Code CLI documentation](https://github.com/pingdotgg/t3code/blob/main/docs/user/cli.md)

## Develop and validate

- Edit the full light and dark palettes in `src/<id>/palette.json` and scoped styles in `src/<id>/theme.css`.
- Run `node scripts/build.mjs` with Node.js 24 to regenerate the distributable JSON files in `themes/`. Add new themes by creating another source directory with the two files.
- Run `scripts/validate.sh` to check build drift and run the pinned community parser and browser CSS guard. It uses Git, npm and Playwright Chromium. The normal Playwright Linux browser dependencies are required.
- Horizon's wallpaper is checked in. To regenerate it, run `python src/frutiger-horizon/artwork.py` with Pillow and NumPy installed.

The screenshots are captures from the community gallery's real T3 Code demo. The themes use ThemeFile v1, with both variants embedded in each distribution. See the [manual submission checklist](docs/community-submissions.md) for the exact files to copy.

Thanks to the [T3 Code project](https://github.com/pingdotgg/t3code) and the [community theme gallery](https://github.com/SunkenInTime/t3-themes) for their theme engine, documented format, validators and demo.

[MIT License](LICENSE)
