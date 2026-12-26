# Post-Quantum Lab

Nine projects about post-quantum cryptography. Each one asks a question and answers it with a working program,
tests, a report and a picture story for a five-year-old.

**Website: <https://darshanc27.github.io/post-quantum-lab/>**

| Question | Code | Tests |
|---|---|---|
| [Can one skipped instruction get bad firmware started?](https://darshanc27.github.io/post-quantum-lab/pqc-secure-boot/) | [pqc-secure-boot](https://github.com/DarshanC27/pqc-secure-boot) | 18 passed |
| [Do crypto libraries agree about the same key file?](https://darshanc27.github.io/post-quantum-lab/pqc-key-conformance/) | [pqc-key-conformance](https://github.com/DarshanC27/pqc-key-conformance) | 28 passed |
| [How small can post-quantum certificates get?](https://darshanc27.github.io/post-quantum-lab/pqc-merkle-tree-ca/) | [pqc-merkle-tree-ca](https://github.com/DarshanC27/pqc-merkle-tree-ca) | 171 passed |
| [Can the compiler hide a timing leak?](https://darshanc27.github.io/post-quantum-lab/pqc-constant-time-checker/) | [pqc-constant-time-checker](https://github.com/DarshanC27/pqc-constant-time-checker) | 52 passed |
| [Which check should a relay in space do last?](https://darshanc27.github.io/post-quantum-lab/pqc-space-dtn/) | [pqc-space-dtn](https://github.com/DarshanC27/pqc-space-dtn) | 51 passed |
| [How many later messages can a key thief read?](https://darshanc27.github.io/post-quantum-lab/pqc-messaging-ratchet/) | [pqc-messaging-ratchet](https://github.com/DarshanC27/pqc-messaging-ratchet) | 78 passed |
| [Can a monitor notice when TLS quietly goes back to old keys?](https://darshanc27.github.io/post-quantum-lab/pqc-tls-downgrade-monitor/) | [pqc-tls-downgrade-monitor](https://github.com/DarshanC27/pqc-tls-downgrade-monitor) | 53 passed |
| [Can a satellite change its keys without ever locking the ground out?](https://darshanc27.github.io/post-quantum-lab/pqc-cubesat-rekeying/) | [pqc-cubesat-rekeying](https://github.com/DarshanC27/pqc-cubesat-rekeying) | 56 passed |
| [What keeps a DNS server alive when its answers grow?](https://darshanc27.github.io/post-quantum-lab/pqc-dnssec-testbed/) | [pqc-dnssec-testbed](https://github.com/DarshanC27/pqc-dnssec-testbed) | 41 passed |

## This repository

This is the website. It is plain HTML and CSS, written by one Python script with no dependencies.

    python tools/build.py            # write every page from data/
    python tools/build.py --check    # what the automatic check runs: pages up to date, links work, numbers have a source

`data/P01.json` and the others are copies of each project's own `project.json`. `data/faces.json` holds the words on the stamps.
`tools/stamps.py` and `tools/drawing.py` draw the pictures.

The code is under the MIT licence. The fonts, Hammersmith One and Cabin, are under the SIL Open Font Licence (see `assets/`).
