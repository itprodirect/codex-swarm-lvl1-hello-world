# codex-swarm-lvl1-hello-world

Hello-world repo to practice Codex multi-agent workflow.

## Run

```bash
python -m venv .venv
source .venv/Scripts/activate  # Git Bash on Windows
pip install -e ".[dev]"
pytest -q
swarm-hello --name Nick
swarm-hello --name Nick --json
```
