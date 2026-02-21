# Allowed Terminal Commands

The following commands are allowed for automatic execution by the agent. 

> [!NOTE]
> For Unix shells, a command is matched if the tokens in this list form a prefix of the command being executed.
> This list is designed to prevent global environment pollution by prioritizing `uv`, `.venv`, and `pnpm`.

## Shell / Filesystem Operations (Read-only / Safe)
- `ls`
- `pwd`
- `cat`
- `grep`
- `find`
- `du -sh`
- `df -h`

## Git Operations
- `git status`
- `git diff`
- `git log`
- `git remote -v`
- `git branch`
- `git show`
- `git rev-parse`

## Python / Environment Management (uv & venv)
- `uv run`
- `uv pip list`
- `uv pip show`
- `uv pip install`
- `uv add`
- `uv remove`
- `uv lock`
- `uv sync`
- `.venv/bin/python`
- `./.venv/bin/python`

## Project Specific (OpenClaw & Node)
- `pnpm gateway:dev`
- `pnpm tui:dev`
- `pnpm test:live`
- `pnpm molty:rpc`
- `node openclaw.mjs`
- `pnpm install`
- `pnpm add`
- `pnpm remove`

## System Info
- `uname -a`
- `sw_vers`
- `top -l 1`
- `ps aux`
