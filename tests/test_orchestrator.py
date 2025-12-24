from src.agile_orchestrator import Orchestrator, Task


def test_orchestrator_runs_and_rejects_sensitive_task():
    orch = Orchestrator()
    orch.add_task(Task("t1", "A normal task"))
    orch.add_task(Task("t2", "Sensitive task", {"sensitive": True}))

    summary = orch.run_once()

    assert any(item for item in summary if item['id'] == 't1' and item['status'] == 'done')
    assert any(item for item in summary if item['id'] == 't2' and item['status'] == 'rejected')
