SPHINXBUILD ?= $(shell if [ -x venv/bin/sphinx-build ]; then echo venv/bin/sphinx-build; else echo sphinx-build; fi)
SOURCEDIR = source
BUILDDIR = build

.PHONY: help html clean

help:
	@$(SPHINXBUILD) -M help "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)

html:
	@$(SPHINXBUILD) -M html "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)

clean:
	rm -rf "$(BUILDDIR)"
