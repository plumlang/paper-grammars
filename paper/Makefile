.PHONY: all tables clean watch
# Tables come from the harness results (../results/*.json); `make tables` regenerates them.
all:
	latexmk -pdf -interaction=nonstopmode main.tex
tables:
	python3 scripts/tables.py
watch:
	latexmk -pdf -pvc main.tex
clean:
	latexmk -C
