#!/bin/bash
#
# Zakarchy installer: puts the full theme straight into Omarchy's themes folder
# (~/.config/omarchy/themes/zakarchy), so it shows up in the theme menu
# (Super + Ctrl + Shift + Space), then applies it.
#
#   curl -fsSL https://raw.githubusercontent.com/SahZikO/zakarchy-theme/main/install.sh | bash
#
# Why not `omarchy theme install`? Omarchy treats a theme folder that holds a
# .git *directory* as a stranger's clone and drops its .lua files, which takes
# the animations, glass and glow with it. This script keeps the git history in
# ~/.local/share/zakarchy/repo.git and leaves only a .git *file* in the theme
# folder, so Omarchy loads the whole theme and you can still update it.
# Run the same command again to update.

set -euo pipefail

REPO_URL="${ZAKARCHY_REPO:-https://github.com/SahZikO/zakarchy-theme.git}"
BRANCH="${ZAKARCHY_BRANCH:-main}"
THEME_DIR="$HOME/.config/omarchy/themes/zakarchy"
GIT_DIR="$HOME/.local/share/zakarchy/repo.git"

purple=$'\e[38;2;183;148;246m'; dim=$'\e[38;2;122;107;154m'; reset=$'\e[0m'
say() { printf '%s==>%s %s\n' "$purple" "$reset" "$*"; }

command -v git >/dev/null || { echo "git is required" >&2; exit 1; }
command -v omarchy >/dev/null || { echo "This theme is for Omarchy (https://omarchy.org)" >&2; exit 1; }

printf '%s\n' "$purple" \
  '  ╺━┓┏━┓╻┏ ┏━┓┏━┓┏━╸╻ ╻╻ ╻' \
  '  ┏━┛┣━┫┣┻┓┣━┫┣┳┛┃  ┣━┫┗┳┛' \
  '  ┗━╸╹ ╹╹ ╹╹ ╹╹┗╸┗━╸╹ ╹ ╹ ' \
  "$dim  a cozy purple night for Omarchy$reset" ''

if [[ -e $GIT_DIR && -f $THEME_DIR/.git ]]; then
  say "Updating Zakarchy"
  git -C "$THEME_DIR" pull --ff-only --quiet
else
  if [[ -e $THEME_DIR || -L $THEME_DIR ]]; then
    backup="$THEME_DIR.backup.$(date +%s)"
    say "Moving the existing zakarchy theme to $backup"
    mv "$THEME_DIR" "$backup"
  fi
  rm -rf "$GIT_DIR"
  mkdir -p "$(dirname "$GIT_DIR")" "$(dirname "$THEME_DIR")"
  say "Downloading Zakarchy into $THEME_DIR"
  git clone --quiet --depth 1 --branch "$BRANCH" --separate-git-dir "$GIT_DIR" -- "$REPO_URL" "$THEME_DIR"
fi

say "Applying the theme"
omarchy theme set zakarchy

# Optional: keep Firefox, Zen and Spotify (spicetify) in the colours of
# whatever Omarchy theme is set. Asks on the terminal even under `curl | bash`.
HOOK="$HOME/.config/omarchy/hooks/theme-set.d/zakarchy-app-sync"
if [[ -f $HOOK ]]; then
  omarchy hook install theme-set "$THEME_DIR/hooks/zakarchy-app-sync" >/dev/null
  bash "$HOOK" zakarchy
elif [[ -r /dev/tty ]]; then
  printf '%s==>%s Also theme Firefox, Zen and Spotify with your Omarchy colours? [y/N] ' "$purple" "$reset"
  read -r answer </dev/tty || answer=""
  if [[ $answer == [yY]* ]]; then
    omarchy hook install theme-set "$THEME_DIR/hooks/zakarchy-app-sync" >/dev/null
    bash "$HOOK" zakarchy
    say "Synced. Restart Firefox / Zen to see it. For Spotify, see \"Spotify setup\" in the README."
  fi
fi

say "Done. Pick it any time from the theme menu, and change wallpapers with Super + Ctrl + Space."
