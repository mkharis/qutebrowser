import catppuccin

config.load_autoconfig(False)

catppuccin.setup(c, 'mocha', True)

c.auto_save.session = True

c.colors.webpage.darkmode.enabled = True
c.colors.webpage.preferred_color_scheme = "dark"

c.tabs.position = "left"
c.tabs.show = "multiple"

c.fonts.default_family = ["JetBrainsMono Nerd Font", "JetBrains Mono", "monospace"]

c.url.searchengines = {
    "DEFAULT": "https://duckduckgo.com/?q={}",
    "g": "https://www.google.com/search?q={}",
    "gh": "https://github.com/search?q={}",
    "yt": "https://www.youtube.com/results?search_query={}",
}
