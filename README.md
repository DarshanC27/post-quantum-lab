# Post-Quantum Lab

One project about post-quantum cryptography. Each one asks a question and answers it with a working program,
tests, a report and a picture story for a five-year-old.

**Website: <https://darshanc27.github.io/post-quantum-lab/>**

| Question | Code | Tests |
|---|---|---|
| [Can one skipped instruction get bad firmware started?](https://darshanc27.github.io/post-quantum-lab/pqc-secure-boot/) | [pqc-secure-boot](https://github.com/DarshanC27/pqc-secure-boot) | 18 passed |

## This repository

This is the website. It is plain HTML and CSS, written by one Python script with no dependencies.

    python tools/build.py            # write every page from data/
    python tools/build.py --check    # what the automatic check runs: pages up to date, links work, numbers have a source

`data/P01.json` and the others are copies of each project's own `project.json`. `data/faces.json` holds the words on the stamps.
`tools/stamps.py` and `tools/drawing.py` draw the pictures.

The code is under the MIT licence. The fonts, Hammersmith One and Cabin, are under the SIL Open Font Licence (see `assets/`).
