LATEXMK = latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error
DEPS = layout.tex refs.bib $(wildcard ../figures/*.png)

.PHONY: all en zh clean
all: en zh
en: porous_frontier_en.pdf
zh: porous_frontier_zh.pdf

porous_frontier_en.pdf: main_en.tex $(DEPS)
	$(LATEXMK) -jobname=porous_frontier_en main_en.tex

porous_frontier_zh.pdf: main_zh.tex $(DEPS)
	$(LATEXMK) -jobname=porous_frontier_zh main_zh.tex

clean:
	latexmk -c -jobname=porous_frontier_en main_en.tex
	latexmk -c -jobname=porous_frontier_zh main_zh.tex
	$(RM) $(foreach edition,en zh,$(addprefix porous_frontier_$(edition),.bbl .bcf-SAVE-ERROR .bbl-SAVE-ERROR .synctex.gz))
