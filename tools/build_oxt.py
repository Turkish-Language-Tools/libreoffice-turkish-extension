#!/usr/bin/env python3
"""Package Turkish LibreOffice proofing suite from component submodules into an .oxt extension."""

import argparse
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

HYPH_FILES = ("hyph_tr_TR.dic", "README_hyph_tr_TR.txt")
SPELL_FILES = ("tr_TR.aff", "tr_TR.dic", "README_tr_TR.txt")
THES_FILES = ("th_tr_TR_v2.dat", "th_tr_TR_v2.idx", "README_th_tr_TR.txt")
GRAMMAR_FILES = (
    "Lightproof.py",
    "Lightproof.components",
    "Linguistic.xcu",
    "Jobs.xcu",
    "OptionsDialog.xcu",
    "dialog/options.xdl",
    "pythonpath/tr_grammar_common.py",
    "pythonpath/tr_grammar_deda.py",
    "pythonpath/tr_grammar_institutions.py",
    "pythonpath/tr_grammar_instnames.py",
    "pythonpath/tr_grammar_ki.py",
    "pythonpath/tr_grammar_lexicon.py",
    "pythonpath/tr_grammar_nispet.py",
    "pythonpath/tr_grammar_number.py",
    "pythonpath/tr_grammar_placenames.py",
    "pythonpath/tr_grammar_places.py",
    "pythonpath/tr_grammar_report.py",
    "pythonpath/tr_grammar_roman.py",
    "pythonpath/tr_grammar_rules.py",
    "pythonpath/tr_grammar_settings.py",
)
GRAMMAR_XML = ("Linguistic.xcu", "Jobs.xcu", "OptionsDialog.xcu", "Lightproof.components", "dialog/options.xdl")
NOTICE_FILES = ("LICENSE_NOTICE.txt",)


def make_manifest(include_grammar):
    entries = [
        '    <manifest:file-entry manifest:media-type="application/vnd.sun.star.configuration-data"\n'
        '                         manifest:full-path="dictionaries.xcu" />'
    ]
    if include_grammar:
        for xcu in (name for name in GRAMMAR_XML if name.endswith(".xcu")):
            entries.append(
                '    <manifest:file-entry manifest:media-type="application/vnd.sun.star.configuration-data"\n'
                f'                         manifest:full-path="{xcu}" />'
            )
        entries.append(
            '    <manifest:file-entry manifest:media-type="application/vnd.sun.star.uno-components"\n'
            '                         manifest:full-path="Lightproof.components" />'
        )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<manifest:manifest xmlns:manifest="http://openoffice.org/2001/manifest">\n'
        + "\n".join(entries)
        + "\n</manifest:manifest>\n"
    )


def build_oxt(meta_dir, spell_dir, hyph_dir, thes_dir, grammar_dir, output_path, version, hyph_only=False):
    include_grammar = not hyph_only

    component_files = [(hyph_dir / name, name) for name in HYPH_FILES]
    if not hyph_only:
        component_files.extend((spell_dir / name, name) for name in SPELL_FILES)
        component_files.extend((thes_dir / name, name) for name in THES_FILES)
        component_files.extend((grammar_dir / name, name) for name in GRAMMAR_FILES)
    component_files.extend((meta_dir / name, name) for name in NOTICE_FILES)

    required_meta = [meta_dir / "description.xml", meta_dir / "dictionaries.xcu"]
    for fpath in required_meta + [p for p, _ in component_files]:
        if not fpath.is_file():
            raise FileNotFoundError(f"Missing required extension file: {fpath}")

    ET.parse(meta_dir / "dictionaries.xcu")
    if include_grammar:
        for name in GRAMMAR_XML:
            ET.parse(grammar_dir / name)

    desc_text = (meta_dir / "description.xml").read_text(encoding="utf-8")
    desc_text, count = re.subn(
        r'(<version\s+value=")[^"]*(")',
        rf"\g<1>{version}\g<2>",
        desc_text,
        count=1,
    )
    if count != 1:
        raise ValueError(f'Could not find <version value="..."> in {meta_dir / "description.xml"}')
    desc_bytes = desc_text.encode("utf-8")
    ET.fromstring(desc_bytes)

    manifest_bytes = make_manifest(include_grammar).encode("utf-8")
    ET.fromstring(manifest_bytes)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("META-INF/manifest.xml", manifest_bytes)
        zf.writestr("description.xml", desc_bytes)
        zf.write(meta_dir / "dictionaries.xcu", arcname="dictionaries.xcu")
        for fpath, arcname in component_files:
            zf.write(fpath, arcname=arcname)

    with zipfile.ZipFile(output_path, "r") as zf:
        bad = zf.testzip()
        if bad is not None:
            raise RuntimeError(f"Corrupt zip entry in {output_path}: {bad}")
        entries = zf.namelist()
    print(f"Built {output_path} ({output_path.stat().st_size:,} bytes): {', '.join(entries)}")


def main():
    parser = argparse.ArgumentParser(description="Build LibreOffice Turkish .oxt extension")
    parser.add_argument("--meta-dir", type=Path, default=Path("."))
    parser.add_argument("--spell-dir", type=Path, default=Path("modules/turkish-spellcheck"))
    parser.add_argument("--hyph-dir", type=Path, default=Path("modules/turkish-hyphenator"))
    parser.add_argument("--thes-dir", type=Path, default=Path("modules/turkish-thesaurus"))
    parser.add_argument("--grammar-dir", type=Path, default=Path("modules/turkish-grammar-checker"))
    parser.add_argument("--version", default="0.8.3")
    parser.add_argument("--hyph-only", action="store_true")
    parser.add_argument("--output", type=Path, default=Path("dist/tr-TR-language-tools-0.8.3.oxt"))
    args = parser.parse_args()
    build_oxt(
        args.meta_dir,
        args.spell_dir,
        args.hyph_dir,
        args.thes_dir,
        args.grammar_dir,
        args.output,
        args.version,
        hyph_only=args.hyph_only,
    )


if __name__ == "__main__":
    main()
