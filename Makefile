# Build the book from the repository root.
#   make vol1        build Volume_01.tex   (likewise vol2 ... vol10)
#   make all         build every volume
#   make clean       remove LaTeX auxiliary files
#   make release V=1 build Volume 1 and copy the PDF into releases/

LATEXMK = latexmk -pdf -interaction=nonstopmode -file-line-error
V ?= 1
NUM = $(shell printf '%02d' $(V))

.PHONY: all clean release $(addprefix vol,1 2 3 4 5 6 7 8 9 10)

all: $(addprefix vol,1 2 3 4 5 6 7 8 9 10)

vol%:
	$(LATEXMK) Volume_$(shell printf '%02d' $*).tex

clean:
	latexmk -C
	rm -f Volume_*.bbl Volume_*.run.xml Volume_*.synctex.gz

release:
	$(LATEXMK) Volume_$(NUM).tex
	mkdir -p releases
	cp Volume_$(NUM).pdf releases/Volume_$(NUM).pdf
