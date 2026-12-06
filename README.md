# kianshafiei.github.io

Portfolio website of Kian Shafiei: architecture, computational design and AI.
Live at https://kianshafiei.github.io

Plain HTML and CSS, no build step. Fonts: IBM Plex Sans (SIL Open Font License).

## Downloadable PDFs

The one-page CV and A4 landscape portfolio are linked from `index.html` and stored in `assets/`.
Their source is in `scripts/`. To rebuild after editing project content or images:

```sh
python -m pip install pillow reportlab
python scripts/build_cv.py
python scripts/build_portfolio.py
```

Review the resulting PDF pages before publishing. The website itself needs no build step.

The Revit project's revised stair-access image and diagram are conceptual illustrations. The original test model and actual checks remain in the demo video. The wide Villa 001 design image is an AI visualisation; construction photographs are labelled separately.
