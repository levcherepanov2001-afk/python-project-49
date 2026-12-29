install:
	uv sync

brain-games:
	uv run brain-games

build:
	uv build

package-install: install build
	uv tool install --force dist/*.whl

lint:
	uv run ruff check src

lint-fix:
	uv run ruff check src --fix
