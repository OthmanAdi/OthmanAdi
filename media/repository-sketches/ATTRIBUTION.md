# Footer sketch artwork

These original SVG drawings adapt the paper, seeded double-pencil strokes, hatching, black technical-name tape and mechanical motion described by [sketchy](https://github.com/OthmanAdi/sketchy) and the local sketch-board skill. The sketches use the repository’s pencil primitives and local fonts.

The generator converts the type to SVG paths. Each drawing renders without installed fonts or network requests.

`gallery.json` records the public repository names, groups, order and star counts for the date printed in the gallery. The first two groups cover original projects with stars. Hidden gems is a curated set of the author’s projects with no stars at the snapshot date. An outlined star marks a zero count. The Python drawing modules supply the captions, geometry and motion for each repository.

Use Python 3.10 or later. Install `requirements.txt` and run `python -B generate.py` from this directory. The generator updates the pictures, manifest and the gallery portion of `Readme.md`. Run `python -B generate.py --check` to verify them without rewriting the outputs.

- Caveat: Copyright 2014 The Caveat Project Authors, https://github.com/googlefonts/caveat. SIL Open Font License 1.1, full notice in `fonts/OFL-Caveat.txt`. The bundled variable font is instantiated at weight 600 for path conversion.
- Courier Prime: Copyright 2015 The Courier Prime Project Authors, https://github.com/quoteunquoteapps/CourierPrime. SIL Open Font License 1.1, full notice in `fonts/OFL-CourierPrime.txt`. The bundled bold face supplies the technical-name labels.

The original WOFF2 font files are preserved unchanged beside their licenses. They are generator inputs, not resources loaded by the SVGs. SVG text equivalents remain in title, description and labelled groups. The README provides linked text alternatives.

Each mechanism has two or three moving parts. Their timing is staggered, and the star count, name and caption stay still. Each animated file also respects the reduced-motion preference. The companion `-static-light.svg` and `-static-dark.svg` files contain no animation styles. Select those first in a picture element when the page prefers reduced motion. This also covers browsers that do not propagate the page's media preference into an SVG image document.

Sketchy is MIT-licensed, copyright 2026 Ahmad Othman Ammar Adi. Its style specifications informed this independent implementation. Its engine is not included.
