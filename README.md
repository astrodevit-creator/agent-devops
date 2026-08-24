# agent-devops

**Agent DevOps** — an autonomous coding pipeline: Issue → Planner → Coder →
Test → Security → Reviewer → PR. Each stage is a pluggable function; the
orchestrator runs them in order, fails fast on the first error, and only opens a
PR when every stage passes. Pure stdlib, fully testable. Wire real agents/CI at
each stage.

> Original project, aligned with the "AI Coding Agent Infrastructure" trend.

## Usage

```python
from devops_pipeline import DevOpsPipeline

pipe = DevOpsPipeline({
    "planner":  lambda issue, ctx: plan(issue),
    "coder":    lambda issue, ctx: write_code(issue),
    "test":     lambda issue, ctx: run_tests(),
    "security": lambda issue, ctx: scan(),
    "reviewer": lambda issue, ctx: review(),
})
run = pipe.run("Add dark mode")
if run.pr_created:
    open_pr(run)
```

## Testing

```bash
pip install -e ".[dev]"
pytest
```

## License

MIT — see [LICENSE](LICENSE).

---

## Links

- 🌐 Website: [huggehub.com](https://www.huggehub.com)
- 💻 GitHub: [@astrodevit-creator](https://github.com/astrodevit-creator)
- 🔗 LinkedIn: [El Badaoui Hatim](https://www.linkedin.com/in/el-badaoui-hatim-it)
