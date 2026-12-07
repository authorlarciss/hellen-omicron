PY := .venv/bin/python
RUFF := .venv/bin/ruff
MYPY := .venv/bin/mypy
PYTEST := .venv/bin/pytest
HELLEN := .venv/bin/hellen

.PHONY: install check fmt types test gen

install:
	uv sync --extra dev

check:
	$(HELLEN) check .

fmt:
	$(RUFF) format .
	$(RUFF) check --fix .

types:
	$(MYPY) .

test:
	$(PYTEST)

gen:
	$(HELLEN) new /tmp/hellen-probe --domain=probe --force
	$(HELLEN) check /tmp/hellen-probe
