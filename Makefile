PLUM ?= ../plumlang
SRC = $(PLUM)/src

oracle/oracle: oracle/oracle.c
	cc -O1 -std=c11 -I$(SRC) -I$(PLUM)/include $< $(SRC)/lexer/*.c $(SRC)/diag/*.c $(SRC)/util/*.c -lm -o $@

setup:
	cd harness && npm ci && uv venv -q .venv && uv pip install -q --python .venv/bin/python pygments tree-sitter -e ../../pygments-plum ../../tree-sitter-plum

spike: oracle/oracle
	harness/.venv/bin/python harness/run.py
