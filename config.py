import catppuccin

# ==============================================================================
# Core
# ==============================================================================
# Ignore GUI/autoconfig settings so config.py is the single source of truth
config.load_autoconfig(False)

# ==============================================================================
# Session
# ==============================================================================
# Automatically save open tabs and windows on exit
c.auto_save.session = True
# Load restored tabs lazily to speed up startup and reduce memory usage
c.session.lazy_restore = True

# ==============================================================================
# Theme & Appearance
# ==============================================================================
# Apply Catppuccin Mocha theme (True = use the same background for even/odd completion rows)
catppuccin.setup(c, "mocha", True)

# Prefer dark color scheme on websites that support it, and force dark mode as fallback
c.colors.webpage.preferred_color_scheme = "dark"
c.colors.webpage.darkmode.enabled = True

# UI font family fallback chain
c.fonts.default_family = ["JetBrainsMono Nerd Font", "JetBrains Mono", "monospace"]

# Show vertical tabs on the left only when more than one tab is open
c.tabs.position = "left"
c.tabs.show = "multiple"

# ==============================================================================
# Search Engines
# ==============================================================================
c.url.searchengines = {
    "DEFAULT": "https://duckduckgo.com/?q={}",
    "g": "https://www.google.com/search?q={}",
    "gh": "https://github.com/search?q={}",
    "yt": "https://www.youtube.com/results?search_query={}",
}

# ==============================================================================
# Keybindings
# ==============================================================================
# Shared mpv command: up to 1080p, safe hardware decoding, and ID/EN subtitles
MPV_CMD = (
    "mpv --hwdec=auto-safe "
    '--ytdl-format="bestvideo[height<=1080]+bestaudio/best" '
    "--slang=id,en "
    """--ytdl-raw-options='write-subs=,write-auto-subs=,sub-langs="id,en.*"'"""
)

# Play current page video in mpv
config.bind(",m", f"spawn {MPV_CMD} {{url}}")
# Hint a link and play its video in mpv
config.bind(",M", f"hint links spawn {MPV_CMD} {{hint-url}}")
