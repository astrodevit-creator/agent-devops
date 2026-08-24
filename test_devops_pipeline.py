from devops_pipeline import DevOpsPipeline, STAGES, PipelineRun
import pytest


def test_requires_all_handlers():
    with pytest.raises(ValueError):
        DevOpsPipeline({"planner": lambda i, c: "x"})  # missing others


def make_handlers(fail_at: str = None):
    def h(stage):
        def fn(issue, ctx):
            if stage == fail_at:
                raise RuntimeError(f"{stage} failed")
            return f"{stage}:done"
        return fn
    return {s: h(s) for s in STAGES}


def test_full_pipeline_passes_and_creates_pr():
    pipe = DevOpsPipeline(make_handlers())
    run = pipe.run("fix login bug")
    assert run.passed is True
    assert run.pr_created is True
    assert len(run.results) == len(STAGES)
    assert all(r.ok for r in run.results)


def test_pipeline_fails_fast_on_stage_error():
    pipe = DevOpsPipeline(make_handlers(fail_at="security"))
    run = pipe.run("feature x")
    assert run.passed is False
    assert run.pr_created is False
    # planner, coder, test ran; security failed; reviewer never ran
    stages_run = [r.stage for r in run.results]
    assert stages_run == ["planner", "coder", "test", "security"]
    assert run.results[-1].stage == "security"
    assert run.results[-1].ok is False


def test_context_passed_through():
    seen = {}
    def capture(stage):
        def fn(issue, ctx):
            seen[stage] = ctx.get("branch")
            return "ok"
        return fn
    pipe = DevOpsPipeline({s: capture(s) for s in STAGES})
    pipe.run("t", ctx={"branch": "feat/1"})
    assert all(seen[s] == "feat/1" for s in STAGES)
