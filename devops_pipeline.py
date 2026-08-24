"""agent-devops.

"Agent DevOps" — an autonomous coding pipeline: Issue → Planner → Coder →
Test → Security → Reviewer → PR. Each stage is a pluggable function; the
orchestrator runs them in order, stops on the first failure, and records a
trace. Pure stdlib, fully testable. Wire real agents/CI at each stage.

> Original project, aligned with the "AI Coding Agent Infrastructure" trend.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Dict, List, Optional


STAGES = ["planner", "coder", "test", "security", "reviewer"]


@dataclass
class StageResult:
    stage: str
    ok: bool
    output: str = ""


@dataclass
class PipelineRun:
    issue: str
    results: List[StageResult] = field(default_factory=list)
    pr_created: bool = False

    @property
    def passed(self) -> bool:
        return all(r.ok for r in self.results) and len(self.results) == len(STAGES)


class DevOpsPipeline:
    def __init__(self, handlers: Dict[str, Callable[[str, dict], str]]):
        missing = set(STAGES) - set(handlers)
        if missing:
            raise ValueError(f"missing handlers: {missing}")
        self.handlers = handlers

    def run(self, issue: str, ctx: Optional[dict] = None) -> PipelineRun:
        ctx = ctx or {}
        run = PipelineRun(issue=issue)
        for stage in STAGES:
            try:
                out = self.handlers[stage](issue, ctx)
                run.results.append(StageResult(stage, True, out))
            except Exception as e:
                run.results.append(StageResult(stage, False, str(e)))
                break  # fail-fast: no PR if any stage fails
        if run.passed:
            run.pr_created = True
        return run
