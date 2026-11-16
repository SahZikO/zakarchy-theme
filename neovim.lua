-- The palette is copied from colors.toml. aether.nvim on its own never uses
-- `accent` and draws floats, search and titles in blue, so on_colors and
-- on_highlights below move the focus colours over to the lavender accent.

local accent = "#b794f6"

return {
  {
    "bjarneo/aether.nvim",
    branch = "v3",
    name = "aether",
    priority = 1000,
    opts = {
      styles = {
        comments = { italic = true },
        keywords = { italic = false },
      },

      colors = {
        bg = "#16121f",
        dark_bg = "#110d19",
        darker_bg = "#0b0812",
        lighter_bg = "#221b31",

        fg = "#ddd3f5",
        dark_fg = "#a395c4",
        light_fg = "#cbbfe8",
        bright_fg = "#f2ecff",
        muted = "#7a6b9a",

        red = "#f47fa4",
        yellow = "#f5cf8f",
        orange = "#f2a57e",
        green = "#a8e0c5",
        cyan = "#94c8f0",
        blue = "#8fa8ff",
        magenta = "#e29bf2",
        brown = "#7a5670",

        bright_red = "#ff9ab8",
        bright_yellow = "#ffdfa8",
        bright_green = "#b794f6",
        bright_cyan = "#b0dcfa",
        bright_blue = "#a9bcff",
        bright_magenta = "#efb5fa",

        accent = accent,
        cursor = accent,
        foreground = "#ddd3f5",
        background = "#16121f",
        selection = "#3a2d5c",
        selection_foreground = "#f2ecff",
        selection_background = "#3a2d5c",
      },

      on_colors = function(c)
        local util = require("aether.utils")

        -- Float borders and search glow lavender instead of blue.
        c.border_highlight = util.blend_bg(accent, 0.7)
        c.bg_search = util.blend_bg(accent, 0.3)

        -- A quieter cursor line than the default 20% foreground wash.
        c.cursorline_bg = c.lighter_bg

        -- Git "changed" uses lantern gold so it never looks like the accent.
        c.git.change = c.yellow
      end,

      on_highlights = function(hl, c)
        hl.Cursor = { fg = c.bg, bg = accent }
        hl.CursorLineNr = { fg = accent, bold = true }
        hl.MatchParen = { fg = accent, bold = true, underline = true }
        hl.IncSearch = { fg = c.bg, bg = accent, bold = true }
        hl.CurSearch = "IncSearch"

        hl.FloatTitle = { fg = accent, bg = c.bg_float, bold = true }
        hl.TabLineSel = { fg = c.bg, bg = accent, bold = true }
        hl.Title = { fg = accent, bold = true }
        hl.PmenuSel = { bg = c.selection, fg = c.bright_fg, bold = true }
        hl.WinSeparator = { fg = c.selection, bold = true }

        -- Functions stay periwinkle so code doesn't turn into a wall of purple;
        -- keywords take the orchid pink.
        hl.Keyword = { fg = c.magenta, bold = true }
        hl.Statement = { fg = c.magenta, bold = true }
      end,
    },
  },
  {
    "LazyVim/LazyVim",
    opts = {
      colorscheme = "aether",
    },
  },
}
