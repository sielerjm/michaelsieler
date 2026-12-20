# Welcome to the repo for MichaelSieler.com

MichaelSieler.com is a space to provide an overview of my research and work experience, projects, and publications. You can find the site [here](https://www.michaelsieler.com).

I am a postdoctoral researcher in the Liberti Lab at the University of Geneva, with a Ph.D. in Microbiology from Oregon State University.

## Building the site

```bash
pip install -r requirements.txt
make html                      # site in _build/html
python3 tools/build_check.py   # must say: 0 errors, 0 warnings
```

Every pull request is built and checked automatically (GitHub Actions, "Build check" and "Deploy to GitHub Pages"). Every push to `master` is built and published to GitHub Pages at `www.michaelsieler.com`, and so is each weekly publications update. Old `michaelsieler.com/en/latest/...` links forward to the same page (`tools/make_redirects.py`, checked by `tools/redirect_check.py`).

Moving from Read the Docs: until the domain's DNS points at GitHub Pages, Read the Docs still serves the live site from `master`; its config (`.readthedocs.yaml`) is removed once the switch is checked.

If you find an error please let us know [here](https://github.com/sielerjm/michaelsieler/issues) and if you'd like to contribute please get in touch [here](mailto:Michael.SielerJr@UniGe.ch). Thanks!

<p align="center">
  <img src="Media/logo/MS_Logo_Clr-WhBG-200px.png" alt="Site Logo">
</p>
