# Configuration file for the Sphinx documentation builder.
#
# This file only contains a selection of the most common options. For a full
# list see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Path setup --------------------------------------------------------------

# If extensions (or modules to document with autodoc) are in another directory,
# add these directories to sys.path here. If the directory is relative to the
# documentation root, use os.path.abspath to make it absolute, like shown here.
#
# import os
# import sys
# sys.path.insert(0, os.path.abspath('.'))


# -- Project information -----------------------------------------------------

project = 'Michael Sieler'
copyright = '2026, Michael Sieler'
author = 'Michael Sieler'


# -- General configuration ---------------------------------------------------

# Add any Sphinx extension module names here, as strings. They can be
# extensions coming with Sphinx (named 'sphinx.ext.*') or your custom
# ones.
extensions = [
    #"sphinx_comments",
    #"sphinx_design",
    "sphinx_tabs.tabs",
    "sphinxcontrib.icon",
]

comments_config = {
    #"hypothesis": True
}


# Add any paths that contain templates here, relative to this directory.
templates_path = ['_templates']

# List of patterns, relative to source directory, that match files and
# directories to ignore when looking for source files.
# This pattern also affects html_static_path and html_extra_path.
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store', 'private', 'Archive', '.venv', 'out', 'unused-media']


# -- Options for HTML output -------------------------------------------------

# The name for this set of Sphinx documents.  If None, it defaults to
# "<project> v<release> documentation".
html_title = "Michael Sieler"

# The theme to use for HTML and HTML Help pages.  See the documentation for
# a list of builtin themes.
# html_theme = 'sphinx_rtd_theme'
html_theme = "sphinx_book_theme"

html_theme_options = {
    "use_sidenotes": True,
    "show_toc_level": 2,
#    "announcement": (
#        "🔍👨🏻‍🔬 Seeking <b><a class='reference internal' href = 'https://www.michaelsieler.com/Career/postdoc.html'>postdoctoral</a></b> opportunities. 🧑🏻‍💻🧬📊"
#        #"📖🎓 Now offering <b><a class='reference internal' href = 'https://www.michaelsieler.com/Services/tutoring.html'>tutoring</a></b> and <b><a class='reference #internal' href = 'https://www.michaelsieler.com/Services/consulting.html'>consulting</a></b> services 📝📚"
#    ),
}


html_context = {
   "default_mode": "light" # Set default mode to light for the theme
}

html_logo = 'Media/logo/MS_Logo_Clr-WhBG-200px.png'

# The suffix of source filenames.
source_suffix = '.rst'

# The encoding of source files.
#source_encoding = 'utf-8-sig'

# The master toctree document.
master_doc = 'index'


# Add any paths that contain custom static files (such as style sheets) here,
# relative to this directory. They are copied after the builtin static files,
# so a file named "default.css" will overwrite the builtin "default.css".
html_static_path = ['_static']

# Extra files copied to the HTML root: robots.txt, and for GitHub Pages the
# CNAME (the site's address) and .nojekyll (serve _static/ as it is).
html_extra_path = ['_extra']

# The site's address, used for canonical links. www.michaelsieler.com is the
# main address (GitHub Pages). While Read the Docs still builds the site, it
# keeps its own address so canonical links never point at a page not yet served.
import os
html_baseurl = os.environ.get("READTHEDOCS_CANONICAL_URL", "https://www.michaelsieler.com/")

# Signal generative-AI crawlers not to use page content for training
html_meta = {
    "robots": "noai, noimageai",
}

# These paths are either relative to html_static_path
# or fully qualified paths (eg. https://...)
html_css_files = [
    'css/custom.css',
    'https://cdn.jsdelivr.net/npm/swiper@14/swiper-bundle.min.css',
]

html_js_files = [
    'https://cdn.jsdelivr.net/npm/swiper@14/swiper-bundle.min.js',
    'js/swiper-init.js',
    'js/sidebar-toggles.js',
]

# -- Favicon -----------------------------------------------------------------

html_favicon = 'favicon.ico'

# -- Link check (sphinx-build -b linkcheck; run by .github/workflows/) --------
# Report-only check of outside links. LinkedIn refuses automated requests,
# so its links would always look broken.
linkcheck_ignore = [r'https://www\.linkedin\.com/.*']
linkcheck_timeout = 20
linkcheck_retries = 2
linkcheck_anchors = False
