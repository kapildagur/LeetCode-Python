.DEFAULT_GOAL := help

UV := uv
PNPM := pnpm

PROBLEM ?=

PLANTUML_IMAGE ?= plantuml/plantuml:1.2026.10
GRAPHVIZ_IMAGE ?= leetcode-python/graphviz:2.42.2

.PHONY: help install sync run lint lint-fix format format-check \
        lint-md lint-md-fix walks diagrams test-components docs-preview check clean

help: ## Display available commands
	@echo "LeetCode Python - Development Commands"
	@echo ""
	@awk -F ':.*## ' '/^[a-zA-Z_-]+:.*## / { printf "  %-16s %s\n", $$1, $$2 }' $(MAKEFILE_LIST)

install: ## Install project and development dependencies
	$(UV) sync

sync: ## Synchronize project dependencies
	$(UV) sync --locked

run: ## Execute a LeetCode solution (make run PROBLEM=69)
	@test -n "$(PROBLEM)" || { echo "Usage: make run PROBLEM=69"; exit 1; }
	$(UV) run leetcode-python $(PROBLEM)

lint: ## Check Python code using Ruff
	$(UV) run ruff check .

lint-fix: ## Automatically fix supported Python lint issues
	$(UV) run ruff check . --fix

format: ## Format Python files using Ruff
	$(UV) run ruff format .

format-check: ## Check Python formatting without modifying files
	$(UV) run ruff format . --check

lint-md: ## Check Markdown files
	$(PNPM) lint:md

lint-md-fix: ## Automatically fix supported Markdown issues
	$(PNPM) lint:md:fix

walks: ## Write the Graphviz walk sources from the trace files
	$(UV) run python -I tools/figures/trace_to_dot.py src

diagrams: walks ## Render PlantUML and Graphviz sources to SVG with pinned images
	docker run --rm --user $$(id -u):$$(id -g) -v "$(CURDIR):/data" -w /data \
		$(PLANTUML_IMAGE) -tsvg -nometadata $$(find src -name '*.puml')
	docker build -q -t $(GRAPHVIZ_IMAGE) tools/graphviz
	docker run --rm --user $$(id -u):$$(id -g) -v "$(CURDIR):/data" -w /data \
		--entrypoint sh $(GRAPHVIZ_IMAGE) \
		-c 'for f in $$(find src -name "*.dot"); do dot -Tsvg "$$f" -o "$${f%.dot}.svg" || exit 1; done'

test-components: ## Run the unit and browser tests of the docs components
	pnpm test:components

docs-preview: ## Build a local HTML preview of E0001 with the components enabled
	pnpm docs:preview

check: lint format-check lint-md ## Run all lint and formatting checks

clean: ## Remove Python and tooling cache directories
	find . -type d \( -name __pycache__ -o -name .pytest_cache -o -name .ruff_cache -o -name .mypy_cache -o -name .pyright \) -prune -exec rm -rf {} +
