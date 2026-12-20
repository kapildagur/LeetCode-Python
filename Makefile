.DEFAULT_GOAL := help

UV := uv
PNPM := pnpm

PROBLEM ?=

.PHONY: help install sync run lint lint-fix format format-check \
        lint-md lint-md-fix check clean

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

check: lint format-check lint-md ## Run all lint and formatting checks

clean: ## Remove Python and tooling cache directories
	find . -type d \( -name __pycache__ -o -name .pytest_cache -o -name .ruff_cache -o -name .mypy_cache -o -name .pyright \) -prune -exec rm -rf {} +
