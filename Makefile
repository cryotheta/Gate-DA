# GATE DA — Linear Algebra Curriculum
# Makefile: build all PDFs and generate all figures
# ============================================================================
# Usage:
#   make figures        — run all figure scripts (Python)
#   make topic01        — compile one topic (all 4 PDFs)
#   make all            — figures + all topics
#   make clean          — remove generated files

PYTHON   := python3
ROOT     := $(CURDIR)
# Pass TEXINPUTS so LaTeX finds templates/preamble.sty from any working dir
LATEXMK  := TEXINPUTS="$(ROOT)/templates:$(ROOT)::" latexmk -pdf -interaction=nonstopmode -f
TOPICS   := $(wildcard topics/*)

ENGINE_SCRIPTS := $(wildcard engine/examples/topic*.py)

# ── Figure generation ─────────────────────────────────────────────────────────
.PHONY: figures
figures:
	@echo "==> Generating all figures..."
	@for script in $(ENGINE_SCRIPTS); do \
	    echo "  Running $$script"; \
	    $(PYTHON) $$script || exit 1; \
	done
	@echo "==> Figures done."

# ── Per-topic build (figures then LaTeX) ──────────────────────────────────────
define TOPIC_RULE
.PHONY: topic$(1)
topic$(1): figures
	@echo "==> Compiling topic $(1)..."
	@cd topics/$(2) && \
	    $(LATEXMK) notes.tex || true && \
	    $(LATEXMK) slides_teach.tex || true && \
	    $(LATEXMK) problem_set.tex || true && \
	    $(LATEXMK) slides_problems.tex || true
	@echo "==> Topic $(1) done."
endef

$(eval $(call TOPIC_RULE,01,01_vector_spaces))
$(eval $(call TOPIC_RULE,02,02_subspaces))
$(eval $(call TOPIC_RULE,03,03_linear_independence))
$(eval $(call TOPIC_RULE,04,04_linear_transformations_geo))
$(eval $(call TOPIC_RULE,05,05_matrix_representation))
$(eval $(call TOPIC_RULE,06,06_gaussian_elimination))
$(eval $(call TOPIC_RULE,07,07_matrix_algebra))
$(eval $(call TOPIC_RULE,08,08_determinants))
$(eval $(call TOPIC_RULE,09,09_rank_nullity))
$(eval $(call TOPIC_RULE,10,10_eigenvalues))
$(eval $(call TOPIC_RULE,11,11_diagonalization))
$(eval $(call TOPIC_RULE,12,12_lu_decomposition))
$(eval $(call TOPIC_RULE,13,13_inner_products))
$(eval $(call TOPIC_RULE,14,14_gram_schmidt))
$(eval $(call TOPIC_RULE,15,15_orthogonal_matrices))
$(eval $(call TOPIC_RULE,16,16_projections))
$(eval $(call TOPIC_RULE,17,17_idempotent))
$(eval $(call TOPIC_RULE,18,18_quadratic_forms))
$(eval $(call TOPIC_RULE,19,19_positive_definite))
$(eval $(call TOPIC_RULE,20,20_block_matrices))
$(eval $(call TOPIC_RULE,21,21_svd_theory))
$(eval $(call TOPIC_RULE,22,22_svd_geometry))
$(eval $(call TOPIC_RULE,23,23_change_of_basis))
$(eval $(call TOPIC_RULE,24,24_capstone))

TOPIC_TARGETS := $(shell seq -f "topic%02g" 1 24)

# ── Build all topics ──────────────────────────────────────────────────────────
.PHONY: all
all: $(TOPIC_TARGETS)
	@echo "==> All topics built."

# ── Test figure engine ────────────────────────────────────────────────────────
.PHONY: test-engine
test-engine:
	@echo "==> Running figure engine test suite..."
	@cd engine && $(PYTHON) figengine.py --test --outdir test_output
	@echo "==> Test figures in engine/test_output/"

# ── Clean ─────────────────────────────────────────────────────────────────────
.PHONY: clean
clean:
	@echo "==> Cleaning build artefacts..."
	@find topics -name "*.aux" -o -name "*.log" -o -name "*.fls" \
	             -o -name "*.fdb_latexmk" -o -name "*.nav" \
	             -o -name "*.out" -o -name "*.snm" -o -name "*.toc" \
	             -o -name "*.vrb" | xargs rm -f
	@echo "==> Clean done (PDFs preserved)."

.PHONY: clean-all
clean-all: clean
	@find topics -name "*.pdf" | xargs rm -f
	@find topics -name "figures/*.pdf" -o -name "figures/*.png" | xargs rm -f
	@echo "==> All PDFs removed."
