AUTHOR = 'Zachary Parmley'
SITENAME = 'www.zacharyparmley.com'
SITEURL = ""

PATH = "content"

TIMEZONE = 'America/New_York'

DEFAULT_LANG = 'en'

# Theme
THEME = 'theme'
CSS_FILE = 'main.css'

# Markdown
MARKDOWN = {
    'extension_defaults': {
        'img_path': '',
    },
    'extensions': [
        'markdown.extensions.extra',
        'markdown.extensions.md_in_html',
        'markdown.extensions.attr_list',
        'markdown.extensions.codehilite',
        # 'markdown.extensions.fenced_code',
    ],
    'extension_configs': {
        'markdown.extensions.codehilite': {
            'css_class': 'highlight',
            'guess_lang': False,
            'linenums': False,
        },
    },
    'output_format': 'html5',
}

# Feed generation is usually not desired when developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# Blogroll
LINKS = [
]

# Social widget
SOCIAL = [
    ("github", "https://github.com/zparmley"),
]

DEFAULT_PAGINATION = False

# Uncomment following line if you want document-relative URLs when developing
# RELATIVE_URLS = True
