# Build the lecture decks.
#   make                                  -> the PDFs of all module decks (module_01_... to module_20_...)
#   make module_05_machine_learning.pdf   -> one deck
#   make lectures                         -> the two long decks 01_... and 02_...
#   make notes                            -> presenter versions of the module decks: slide left, speaker notes right
#   make module_05_machine_learning_notes.pdf
#   make clean                            -> remove the build folder (keeps the PDFs)
#
# Faster on several cores: make -j4
# LaTeX runs three times, so that the links, the IDs of the appendix slides and the slide numbers are right.
# All helper files go into build/, which git ignores.

LATEX   ?= pdflatex
LFLAGS   = -interaction=nonstopmode -halt-on-error -output-directory=build
MODULES  = $(basename $(wildcard module_*.tex))
LECTURES = 01_ai_assisted_coding 02_llms_rag_agentic_ai

.PHONY: modules lectures notes clean

modules:  $(addsuffix .pdf,$(MODULES))
lectures: $(addsuffix .pdf,$(LECTURES))
notes:    $(addsuffix _notes.pdf,$(MODULES))

build:
	mkdir -p build

# The deck for the projector. The speaker notes are left out.
%.pdf: %.tex aida_style.sty | build
	$(LATEX) $(LFLAGS) $< > /dev/null
	$(LATEX) $(LFLAGS) $< > /dev/null
	$(LATEX) $(LFLAGS) $< > /dev/null
	cp build/$@ $@

# The presenter version, twice as wide. \WITHNOTES is what aida_style.sty tests for.
%_notes.pdf: %.tex aida_style.sty | build
	$(LATEX) $(LFLAGS) -jobname=$*_notes "\def\WITHNOTES{}\input{$<}" > /dev/null
	$(LATEX) $(LFLAGS) -jobname=$*_notes "\def\WITHNOTES{}\input{$<}" > /dev/null
	$(LATEX) $(LFLAGS) -jobname=$*_notes "\def\WITHNOTES{}\input{$<}" > /dev/null
	cp build/$@ $@

clean:
	rm -rf build
