# Zakarchy

A cozy purple night for [Omarchy](https://omarchy.org). Deep plum surfaces,
a soft lavender accent, orchid pink glows and warm lantern-gold highlights,
with 14 cozy anime and coding wallpapers in 4K.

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

Omarchy already themes **Neovim**, **VS Code** and **Chromium** (plus terminals,
btop, Obsidian and more) from `colors.toml`. Zakarchy ships a small hook that
adds **Firefox**, **Zen** and **Spotify**, and it follows whichever Omarchy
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
    <td><img src="docs/thumbs/02-moonlit-street.jpg" width="240" alt="Moonlit street"></td>
    <td><img src="docs/thumbs/03-lavender-moon-field.jpg" width="240" alt="Lavender moon field"></td>
  </tr>
  <tr>
    <td><img src="docs/thumbs/04-journey-at-dusk.jpg" width="240" alt="Journey at dusk"></td>
    <td><img src="docs/thumbs/05-crescent-moon-bunnies.jpg" width="240" alt="Crescent moon and bunnies"></td>
    <td><img src="docs/thumbs/06-violet-sky.jpg" width="240" alt="Violet sky"></td>
  </tr>
  <tr>
    <td><img src="docs/thumbs/07-railway-twilight.jpg" width="240" alt="Railway at twilight"></td>
    <td><img src="docs/thumbs/08-starry-meadow.jpg" width="240" alt="Starry meadow"></td>
    <td><img src="docs/thumbs/09-gojo-hollow-purple.jpg" width="240" alt="Gojo, Hollow Purple"></td>
  </tr>
  <tr>
    <td><img src="docs/thumbs/10-old-tree-sunset.jpg" width="240" alt="Old tree at sunset"></td>
    <td><img src="docs/thumbs/11-mob-purple-aura.jpg" width="240" alt="Mob, purple aura"></td>
    <td><img src="docs/thumbs/12-late-night-coding.jpg" width="240" alt="Late night coding"></td>
  </tr>
  <tr>
    <td><img src="docs/thumbs/13-saitama-purple.jpg" width="240" alt="Saitama in purple"></td>
    <td><img src="docs/thumbs/14-lelouch-code-geass.jpg" width="240" alt="Lelouch, Code Geass"></td>
  </tr>
</table>

Pick one with `Super + Ctrl + Space` or cycle with `omarchy theme bg next`.

### Credits

All wallpapers belong to their artists. If you are one of them and want yours
credited differently or removed, please open an issue.

| Wallpaper | Source |
|---|---|
| 02 Moonlit street | [pixiv](https://www.pixiv.net/en/users/48449624) via [wallhaven](https://wallhaven.cc/w/1qrelw) |
| 03 Lavender moon field | [wallhaven](https://wallhaven.cc/w/2k17gg) |
| 04 Journey at dusk | [@gmmarady](https://x.com/gmmarady) via [wallhaven](https://wallhaven.cc/w/6le25w) |
| 05 Crescent moon bunnies | [pixiv](https://www.pixiv.net/en/artworks/129181593) via [wallhaven](https://wallhaven.cc/w/rq3v8j) |
| 06 Violet sky | [pixiv](https://www.pixiv.net/artworks/95957510) via [wallhaven](https://wallhaven.cc/w/g7yrld) |
| 07 Railway twilight | [wallhaven](https://wallhaven.cc/w/g836wq) |
| 08 Starry meadow | [pixiv](https://www.pixiv.net/users/41736171) via [wallhaven](https://wallhaven.cc/w/8o5wy1) |
| 10 Old tree at sunset | [pixiv](https://www.pixiv.net/artworks/86644511) via [wallhaven](https://wallhaven.cc/w/x636md) |
| 01 Cozy code | made for Zakarchy, free to use (source: `docs/cozy-code-wallpaper.py`) |
| 09 Gojo, Hollow Purple | Jujutsu Kaisen fan art via [wallhaven](https://wallhaven.cc/w/qrr1w5) |
| 11 Mob, purple aura | Mob Psycho 100 fan art via [wallhaven](https://wallhaven.cc/w/j355w5) |
| 12 Late night coding | [shion](https://www.pixiv.net/artworks/65204496) via [wallhaven](https://wallhaven.cc/w/6k1z3x), recoloured purple |
| 13 Saitama in purple | One-Punch Man fan art via [wallhaven](https://wallhaven.cc/w/lm7o8q) |
| 14 Lelouch, Code Geass | Code Geass fan art via [wallhaven](https://wallhaven.cc/w/mlz991) |

## Palette

<img src="docs/palette.svg" width="100%" alt="Zakarchy palette">

## Thanks

The window motion, glass, shell styling and Vesktop effects are adapted from
[Infrared Snooze](https://github.com/jagrat7/omarchy-infrared-snooze-theme)
by jagrat7, recoloured for a purple night.
