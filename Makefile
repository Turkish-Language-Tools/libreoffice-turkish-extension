PYTHON ?= $(shell command -v python3 >/dev/null 2>&1 && python3 -c "print('ok')" >/dev/null 2>&1 && echo python3 || echo /Library/Developer/CommandLineTools/usr/bin/python3)
VERSION ?= 0.8.2

SPELL_DIR ?= modules/turkish-spellcheck
HYPH_DIR ?= modules/turkish-hyphenator
THES_DIR ?= modules/turkish-thesaurus
GRAMMAR_DIR ?= modules/turkish-grammar-checker

.PHONY: all build build-hyph build-spell build-thes test test-hyph test-spell test-thes test-sync test-grammar oxt clean

all: build test

build: build-hyph build-spell build-thes

build-hyph:
	$(MAKE) -C "$(HYPH_DIR)" PYTHON="$(PYTHON)" build

build-spell:
	$(MAKE) -C "$(SPELL_DIR)" PYTHON="$(PYTHON)" build

build-thes: build-spell
	$(MAKE) -C "$(THES_DIR)" PYTHON="$(PYTHON)" \
		HUNSPELL_DIC="$(abspath $(SPELL_DIR)/tr_TR.dic)" \
		HUNSPELL_AFF="$(abspath $(SPELL_DIR)/tr_TR.aff)" \
		TDK_SYNC="$(abspath $(SPELL_DIR)/data/tdk_sync.tsv)" \
		build

test: test-hyph test-spell test-thes test-sync test-grammar

test-hyph:
	$(MAKE) -C "$(HYPH_DIR)" PYTHON="$(PYTHON)" test

test-spell:
	$(MAKE) -C "$(SPELL_DIR)" PYTHON="$(PYTHON)" test

test-thes: build-thes
	$(MAKE) -C "$(THES_DIR)" PYTHON="$(PYTHON)" \
		HUNSPELL_DIC="$(abspath $(SPELL_DIR)/tr_TR.dic)" \
		HUNSPELL_AFF="$(abspath $(SPELL_DIR)/tr_TR.aff)" \
		TDK_SYNC="$(abspath $(SPELL_DIR)/data/tdk_sync.tsv)" \
		test

test-sync: build-spell build-thes
	$(PYTHON) tools/test_sync.py \
		--sync "$(SPELL_DIR)/data/tdk_sync.tsv" \
		--thes-sync "$(THES_DIR)/data/tdk_sync.tsv" \
		--dic "$(SPELL_DIR)/tr_TR.dic" \
		--dat "$(THES_DIR)/th_tr_TR_v2.dat"

test-grammar:
	$(MAKE) -C "$(GRAMMAR_DIR)" PYTHON="$(PYTHON)" test

oxt: build test
	$(PYTHON) tools/build_oxt.py \
		--meta-dir . \
		--spell-dir "$(SPELL_DIR)" \
		--hyph-dir "$(HYPH_DIR)" \
		--thes-dir "$(THES_DIR)" \
		--grammar-dir "$(GRAMMAR_DIR)" \
		--version "$(VERSION)" \
		--output "dist/tr-TR-language-tools-$(VERSION).oxt"

clean:
	rm -rf dist
