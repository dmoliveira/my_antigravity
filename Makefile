.PHONY: help setup doctor lint check format test install link-siblings scan

help: ## Show this help message
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-18s\033[0m %s\n", $$1, $$2}'

install: ## Run standalone installer and configure global Antigravity environment
	./install.sh

setup: ## Link skills and MCP configs into ~/.gemini/config
	./scripts/setup_local_dev_symlinks.sh

doctor: ## Run integration health checks and diagnostic probes
	python3 scripts/doctor.py

test: ## Run integration tests in a temporary home
	python3 -B -m unittest discover -s tests

scan: ## Audit ecosystem contracts, .agents, and Stripe links across all repos
	python3 scripts/repo_linker.py --scan

link-siblings: ## Scan and symlink canonical AGENTS.md across all sibling project repos
	python3 scripts/repo_linker.py --siblings

lint: ## Run ruff linting
	ruff check .

format: ## Format code with ruff
	ruff format .

check: lint doctor ## Run lint, doctor, and diff checks
	git diff --check
