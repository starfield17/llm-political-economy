LATEXMK = latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error
DEPS = layout.tex refs.bib $(wildcard ../figures/*.png)

.PHONY: all en zh clean
all: en zh
en: llm_political_economy_en.pdf
zh: llm_political_economy_zh.pdf

llm_political_economy_en.pdf: main_en.tex $(DEPS)
	$(LATEXMK) -jobname=llm_political_economy_en main_en.tex

llm_political_economy_zh.pdf: main_zh.tex $(DEPS)
	$(LATEXMK) -jobname=llm_political_economy_zh main_zh.tex

clean:
	latexmk -c -jobname=llm_political_economy_en main_en.tex
	latexmk -c -jobname=llm_political_economy_zh main_zh.tex
	$(RM) $(foreach edition,en zh,$(addprefix llm_political_economy_$(edition),.bbl .bcf-SAVE-ERROR .bbl-SAVE-ERROR .synctex.gz))
