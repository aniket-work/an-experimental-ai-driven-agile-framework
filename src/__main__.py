from .agile_orchestrator import Orchestrator, Task

if __name__ == "__main__":
    orch = Orchestrator()
    orch.add_task(Task("t1", "Draft a proposal outline for experimental RAG-based assistant"))
    orch.add_task(Task("t2", "Generate a safe query plan for document ingestion", {"sensitive": True}))
    summary = orch.run_once()
    print(summary)
