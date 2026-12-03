.PHONY: install check render-help

install:
	python3 -m pip install -r requirements-dev.txt

check:
	python3 scripts/validate_repo.py
	python3 scripts/sync_claude_agents.py --check
	python3 -m unittest discover -s tests -v
	ruff check scripts tests
	bash -n scripts/render_qa.sh

render-help:
	bash scripts/render_qa.sh
