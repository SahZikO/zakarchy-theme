# Zakarchy

A cozy purple night for [Omarchy](https://omarchy.org). Deep plum surfaces,
a soft lavender accent, orchid pink glows and warm lantern-gold highlights,
with 14 cozy anime scenery and coding wallpapers in 4K.

![Zakarchy](preview.png)

## Install

One command. It puts Zakarchy straight into your Omarchy themes folder
(`~/.config/omarchy/themes/zakarchy`), so it shows up in the theme menu
(`Super + Ctrl + Shift + Space`), and applies it:

```bash
curl -fsSL https://raw.githubusercontent.com/SahZikO/zakarchy-theme/main/install.sh | bash
```

Run the same command again to update.

<details>
<summary>Why not <code>omarchy theme install</code>?</summary>

`omarchy theme install` works too, but for safety Omarchy drops the `.lua`
files from any theme folder that holds a `.git` directory, so you lose the
animations, glass and glow. The installer keeps the git history in
`~/.local/share/zakarchy/repo.git` and leaves only a `.git` file in the theme
folder, so the whole theme loads and can still be updated.

```bash
omarchy theme install https://github.com/SahZikO/zakarchy-theme   # colours and wallpapers only
```
</details>

## What's inside

| File | What it does |
|---|---|
| `colors.toml` | the palette; Omarchy generates terminals, btop, VS Code, Obsidian, Chromium and more from it |
| `hyprland.lua` | lavender → orchid gradient borders, soft lavender glow on the focused window, frosted glass, blurred shell surfaces, slow drifting animations |
| `shell.toml` | translucent bar, menus, launcher, notifications and lock screen that wear the border gradient |
| `gum_env.lua` | Omarchy's terminal menus and prompts in lavender and gold |
| `neovim.lua` | aether.nvim with the focus colours moved to the lavender accent |
| `helix.toml` | Helix with the accent on cursor, statusline, headings and jump labels |
| `vencord.theme.css` | Vesktop / Discord: twilight haze over the chat bar, glowing badges, firefly typing dots, lavender server bars |
| `icons.theme` | `Yaru-purple` icons |
| `preview.png` | the theme-menu thumbnail, drawn by `docs/make-preview.py` |
| `install.sh` | the one-line installer |
| `hooks/zakarchy-app-sync` | optional hook that themes Firefox, Zen and Spotify |

## Sync your apps

Omarchy already themes Neovim, VS Code and Chromium (plus terminals,
btop, Obsidian and more) from `colors.toml`. Zakarchy ships a small hook that
adds Firefox, Zen and Spotify, and it follows whichever Omarchy
theme you switch to, not only this one. The installer offers it, or:

```bash
omarchy hook install theme-set ~/.config/omarchy/themes/zakarchy/hooks/zakarchy-app-sync
bash ~/.config/omarchy/hooks/theme-set.d/zakarchy-app-sync
```

| App | How |
|---|---|
| Firefox, Zen | writes `chrome/omarchy-colors.css` into each profile and imports it from `userChrome.css` (your own rules stay). Restart the browser after a theme change |
| Spotify | needs [spicetify](https://spicetify.app): writes an `Omarchy` spicetify theme from the palette and applies it |

### Spotify setup (once)

Install the hook above first, then:

```bash
yay -S spicetify-cli
sudo chmod a+wr /opt/spotify && sudo chmod -R a+wr /opt/spotify/Apps
spicetify -c
bash ~/.config/omarchy/hooks/theme-set.d/zakarchy-app-sync
spicetify backup apply
```

From then on every theme change recolours Spotify by itself. When the Spotify
package updates it wipes spicetify's changes, so run `spicetify backup apply`
again after an update.

## Wallpapers

<table align="center">
  <tr>
    <td><img src="docs/thumbs/01-cozy-code.jpg" width="240" alt="Cozy code"></td>
    <td><img src="docs/thumbs/02-friends-at-dusk.jpg" width="240" alt="Friends at dusk"></td>
    <td><img src="docs/thumbs/03-crescent-moon-bunnies.jpg" width="240" alt="Crescent moon and bunnies"></td>
  </tr>
  <tr>
    <td><img src="docs/thumbs/04-night-shift-coder.jpg" width="240" alt="Night shift coder"></td>
    <td><img src="docs/thumbs/05-violet-sky.jpg" width="240" alt="Violet sky"></td>
    <td><img src="docs/thumbs/06-milky-way.jpg" width="240" alt="Milky Way"></td>
  </tr>
  <tr>
    <td><img src="docs/thumbs/07-railway-twilight.jpg" width="240" alt="Railway at twilight"></td>
    <td><img src="docs/thumbs/08-rainy-window.jpg" width="240" alt="Rainy window"></td>
    <td><img src="docs/thumbs/09-starry-meadow.jpg" width="240" alt="Starry meadow"></td>
  </tr>
  <tr>
    <td><img src="docs/thumbs/10-violet-lake.jpg" width="240" alt="Violet lake"></td>
    <td><img src="docs/thumbs/11-reading-lamp.jpg" width="240" alt="Reading lamp"></td>
    <td><img src="docs/thumbs/12-old-tree-sunset.jpg" width="240" alt="Old tree at sunset"></td>
  </tr>
  <tr>
    <td><img src="docs/thumbs/13-railroad-crossing.jpg" width="240" alt="Railroad crossing"></td>
    <td><img src="docs/thumbs/14-moonlit-grassland.jpg" width="240" alt="Moonlit grassland"></td>
  </tr>
</table>

Pick one with `Super + Ctrl + Space` or cycle with `omarchy theme bg next`.

### Credits

All wallpapers belong to their artists. If you are one of them and want yours
credited differently or removed, please open an issue.

| Wallpaper | Source |
|---|---|
| 01 Cozy code | made for Zakarchy, free to use (source: `docs/cozy-code-wallpaper.py`) |
| 02 Friends at dusk | Frieren: Beyond Journey's End screenshot via [wallhaven](https://wallhaven.cc/w/9ozlpk) |
| 03 Crescent moon bunnies | [pixiv](https://www.pixiv.net/en/artworks/129181593) via [wallhaven](https://wallhaven.cc/w/rq3v8j) |
| 04 Night shift coder | Pasoputi via [wallhaven](https://wallhaven.cc/w/6l7d6q) |
| 05 Violet sky | [pixiv](https://www.pixiv.net/artworks/95957510) via [wallhaven](https://wallhaven.cc/w/g7yrld) |
| 06 Milky Way | [pixiv](https://www.pixiv.net/en/artworks/149167615) via [wallhaven](https://wallhaven.cc/w/e8vzro) |
| 07 Railway twilight | [wallhaven](https://wallhaven.cc/w/g836wq) |
| 08 Rainy window | [@AnYb568](https://x.com/AnYb568/status/2001298623192342712) via [wallhaven](https://wallhaven.cc/w/zpqp6g) |
| 09 Starry meadow | [pixiv](https://www.pixiv.net/users/41736171) via [wallhaven](https://wallhaven.cc/w/8o5wy1) |
| 10 Violet lake | [wallhaven](https://wallhaven.cc/w/3q2vd3) |
| 11 Reading lamp | [pixiv](https://www.pixiv.net/en/artworks/143759824) via [wallhaven](https://wallhaven.cc/w/6l2rk7) |
| 12 Old tree at sunset | [pixiv](https://www.pixiv.net/artworks/86644511) via [wallhaven](https://wallhaven.cc/w/x636md) |
| 13 Railroad crossing | [@banakotakemaru](https://x.com/banakotakemaru/status/2000157716703223951) via [wallhaven](https://wallhaven.cc/w/1qq98w) |
| 14 Moonlit grassland | [wallhaven](https://wallhaven.cc/w/og71gl) |

02, 04, 06, 08, 10, 11, 13 and 14 were recoloured into the Zakarchy palette
with [WallRice](https://www.wallrice.xyz) (Tone Map, 90%).

## Palette

<img src="docs/palette.svg" width="100%" alt="Zakarchy palette">

## Thanks

The window motion, glass, shell styling and Vesktop effects are adapted from
[Infrared Snooze](https://github.com/jagrat7/omarchy-infrared-snooze-theme)
by jagrat7, recoloured for a purple night.
