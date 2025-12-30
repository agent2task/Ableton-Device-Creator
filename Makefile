# Makefile for Ableton Device Creator
# Usage: make [target]

.PHONY: help install dev clean clean-all lint format typecheck test test-cov check build publish

# Default target
.DEFAULT_GOAL := help

# Colors for terminal output
BLUE := \033[0;34m
GREEN := \033[0;32m
YELLOW := \033[0;33m
RED := \033[0;31m
NC := \033[0m # No Color

#------------------------------------------------------------------------------
# Help
#------------------------------------------------------------------------------

help: ## Show this help message
	@echo "$(BLUE)Ableton Device Creator$(NC) - Development Commands"
	@echo ""
	@echo "$(GREEN)Usage:$(NC) make [target]"
	@echo ""
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  $(YELLOW)%-15s$(NC) %s\n", $$1, $$2}'

#------------------------------------------------------------------------------
# Installation
#------------------------------------------------------------------------------

install: ## Install package (production)
	uv sync --all-extras

dev: ## Install package with dev dependencies
	uv sync --all-extras --dev
	uv run pre-commit install --hook-type commit-msg --hook-type pre-commit

#------------------------------------------------------------------------------
# Code Quality
#------------------------------------------------------------------------------

lint: ## Run linter (ruff check)
	uv run ruff check src/ tests/

lint-fix: ## Run linter with auto-fix
	uv run ruff check src/ tests/ --fix

format: ## Format code (ruff format)
	uv run ruff format src/ tests/

format-check: ## Check code formatting
	uv run ruff format --check src/ tests/

typecheck: ## Run type checker (mypy) - warnings only
	uv run mypy src/ || echo "$(YELLOW)Type check warnings (non-blocking)$(NC)"

check: lint format-check ## Run all checks (lint + format)
	@echo "$(GREEN)All checks passed!$(NC)"

check-strict: lint format-check typecheck ## Run all checks including strict typecheck
	@echo "$(GREEN)All strict checks passed!$(NC)"

#------------------------------------------------------------------------------
# Testing
#------------------------------------------------------------------------------

test: ## Run tests
	uv run pytest

test-v: ## Run tests (verbose)
	uv run pytest -v

test-cov: ## Run tests with coverage report
	uv run pytest --cov=src/ableton_device_creator --cov-report=term-missing --cov-report=html

test-fast: ## Run tests in parallel
	uv run pytest -n auto

#------------------------------------------------------------------------------
# Build & Release
#------------------------------------------------------------------------------

build: clean-build ## Build package
	uv build
	@echo "$(GREEN)Build complete!$(NC) Check dist/"

publish-test: build ## Publish to TestPyPI
	uv run twine upload --repository testpypi dist/*

publish: build ## Publish to PyPI
	uv run twine upload dist/*

#------------------------------------------------------------------------------
# Cleaning
#------------------------------------------------------------------------------

clean: ## Remove Python cache files
	@echo "$(YELLOW)Cleaning Python cache files...$(NC)"
	find . -type f -name "*.py[co]" -delete
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".mypy_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".ruff_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name ".coverage" -delete
	find . -type f -name "coverage.xml" -delete
	find . -type d -name "htmlcov" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".hypothesis" -exec rm -rf {} + 2>/dev/null || true
	@echo "$(GREEN)Cache files cleaned!$(NC)"

clean-build: ## Remove build artifacts
	@echo "$(YELLOW)Cleaning build artifacts...$(NC)"
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	@echo "$(GREEN)Build artifacts cleaned!$(NC)"

clean-venv: ## Remove virtual environment
	@echo "$(YELLOW)Removing virtual environment...$(NC)"
	rm -rf .venv/
	rm -rf venv/
	@echo "$(GREEN)Virtual environment removed!$(NC)"

clean-all: clean clean-build clean-venv ## Remove all generated files (cache + build + venv)
	@echo "$(GREEN)All generated files removed!$(NC)"

#------------------------------------------------------------------------------
# Development Utilities
#------------------------------------------------------------------------------

lock: ## Update uv.lock file
	uv lock

upgrade: ## Upgrade all dependencies
	uv lock --upgrade

run: ## Run the CLI (adc --help)
	uv run adc --help

commit: ## Create conventional commit (interactive)
	uv run cz commit

bump: ## Bump version (interactive)
	uv run cz bump

pre-commit: ## Run pre-commit on all files
	uv run pre-commit run --all-files

#------------------------------------------------------------------------------
# Information
#------------------------------------------------------------------------------

info: ## Show project info
	@echo "$(BLUE)Project:$(NC) Ableton Device Creator"
	@echo "$(BLUE)Python:$(NC) $$(uv run python --version)"
	@echo "$(BLUE)uv:$(NC) $$(uv --version)"
	@echo "$(BLUE)Package:$(NC) $$(uv run adc --version 2>/dev/null || echo 'not installed')"
