# libreoffice-turkish-extension

Zero-Java Turkish proofing extension (`.oxt`) for LibreOffice, assembled from four component repositories included as Git submodules:

- [`turkish-spellcheck`](https://github.com/Turkish-Language-Tools/turkish-spellcheck) (`modules/turkish-spellcheck`) — Hunspell spellchecker (`tr_TR.aff`, `tr_TR.dic`)
- [`turkish-hyphenator`](https://github.com/Turkish-Language-Tools/turkish-hyphenator) (`modules/turkish-hyphenator`) — TDK-aligned libhyphen patterns (`hyph_tr_TR.dic`)
- [`turkish-thesaurus`](https://github.com/Turkish-Language-Tools/turkish-thesaurus) (`modules/turkish-thesaurus`) — MyThes v2 thesaurus (`th_tr_TR_v2.dat`, `th_tr_TR_v2.idx`)
- [`turkish-grammar-checker`](https://github.com/Turkish-Language-Tools/turkish-grammar-checker) (`modules/turkish-grammar-checker`) — Lightproof Python-UNO grammar & style checker

## Layout

```text
.
├── .gitmodules              # Submodule definitions for the 4 Turkish-Language-Tools repos
├── modules/                 # Checked-out component submodules
├── description.xml          # LibreOffice extension descriptor
├── dictionaries.xcu         # Spell/hyph/thesaurus registration
├── LICENSE_NOTICE.txt       # Bundled license & attribution notice for the .oxt
├── LICENSE.md               # MPL-2.0
├── tools/
│   ├── build_oxt.py         # Packages submodule outputs into dist/*.oxt
│   └── test_sync.py         # Verifies TDK 2023+ sync across spellcheck & thesaurus
├── dist/                    # Built .oxt packages (generated, gitignored)
└── Makefile
```

## Submodule Setup

After pushing the four component repositories to GitHub, register them as submodules:

```sh
git submodule add https://github.com/Turkish-Language-Tools/turkish-spellcheck.git modules/turkish-spellcheck
git submodule add https://github.com/Turkish-Language-Tools/turkish-hyphenator.git modules/turkish-hyphenator
git submodule add https://github.com/Turkish-Language-Tools/turkish-thesaurus.git modules/turkish-thesaurus
git submodule add https://github.com/Turkish-Language-Tools/turkish-grammar-checker.git modules/turkish-grammar-checker
```

For subsequent clones:

```sh
git clone --recurse-submodules https://github.com/Turkish-Language-Tools/libreoffice-turkish-extension.git
```

## Build & Test

```sh
make build   # Build hyphenation, spellcheck, and thesaurus submodules
make test    # Run all component test suites plus cross-submodule TDK sync check
make oxt     # Build and validate dist/tr-TR-language-tools-0.6.2.oxt
```

You can also override submodule locations (e.g., to test against sibling working copies):

```sh
make oxt \
  SPELL_DIR=../turkish-spellcheck \
  HYPH_DIR=../turkish-hyphenator \
  THES_DIR=../turkish-thesaurus \
  GRAMMAR_DIR=../turkish-grammar-checker
```

## Standing Editorial & Sync Policy

- **Post-2023 TDK forms strictly enforced** via `turkish-spellcheck/data/tdk_sync.tsv`.
- `make test-sync` ensures both `turkish-spellcheck` and `turkish-thesaurus` stay strictly synchronized (including matching copies of `tdk_sync.tsv`).

## Licensing

This repository and packaging scripts are licensed under the **Mozilla Public License v2.0 (MPL-2.0)** — see [LICENSE.md](LICENSE.md). Component-level upstream attributions and license notices are preserved in [LICENSE_NOTICE.txt](LICENSE_NOTICE.txt) and inside each submodule repository.
