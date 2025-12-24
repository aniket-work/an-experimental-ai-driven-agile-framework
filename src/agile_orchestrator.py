"""
ai-driven agile orchestrator - professional, documented PoC
"""
from typing import List, Dict, Any

class Task:
    """A lightweight task object representing a discrete unit of work."""
    def __init__(self, id: str, description: str, context: Dict[str, Any] = None):
        self.id = id
        self.description = description
        self.context = context or {}
        self.status = "pending"
        self.result = None

    def to_dict(self) -> Dict[str, Any]:
        return {"id": self.id, "description": self.description, "status": self.status, "result": self.result}


def policy_check(task: Task) -> bool:
    """Return True if task passes safety checks.

    This function is intentionally simple for the PoC but highlights
    the place to implement allowlists, role checks, or policy engines.
    """
    if task.context.get("sensitive"):
        return False
    return True


def retrieve_context(query: str) -> List[str]:
    """Stub for retrieval - replace with vector DB calls in real deployments."""
    return [f"doc snippet for: {query}"]


def call_llm(prompt: str) -> str:
    """LLM adapter stub. Swap for a real client (OpenAI, Azure, local model).

    Keep adapter small so it is replaceable and testable.
    """
    return f"[LLM RESPONSE] Based on: {prompt[:160]}"


class Orchestrator:
    """Orchestrates tasks through the PoC pipeline."""

    def __init__(self):
        self.tasks: List[Task] = []

    def add_task(self, task: Task):
        self.tasks.append(task)

    def run_once(self) -> List[Dict[str, Any]]:
        """Process pending tasks and return a summary list."""
        for task in self.tasks:
            if task.status != "pending":
                continue

            if not policy_check(task):
                task.status = "rejected"
                task.result = "Rejected by policy"
                continue

            context = retrieve_context(task.description)
            prompt = f"Context: {context}\nTask: {task.description}\nRespond with concise action steps."
            response = call_llm(prompt)

            # Basic validation
            if not response or "[LLM RESPONSE]" not in response:
                task.status = "failed"
                task.result = "Invalid LLM response"
                continue

            task.status = "done"
            task.result = response

        return [t.to_dict() for t in self.tasks]
