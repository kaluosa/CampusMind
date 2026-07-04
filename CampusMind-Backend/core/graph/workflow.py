from typing import Any

from core.agents.doc_gen_agent import DocGenAgent
from core.agents.form_agent import FormAgent
from core.agents.intent_agent import IntentAgent
from core.graph.node_def import WorkflowState


class WorkflowEngine:
    def __init__(self) -> None:
        self.intent_agent = IntentAgent()
        self.form_agent = FormAgent()
        self.doc_agent = DocGenAgent()

    def run(self, user_input: str, applicant: dict[str, Any]) -> WorkflowState:
        state = WorkflowState(user_input=user_input, current_user=applicant)
        intent = self.intent_agent.recognize(user_input)
        state.transaction_type = intent.get("transaction_type", "unknown")
        state.extracted_info = intent.get("extracted_info", {})
        state.form_data = state.extracted_info
        validation = self.form_agent.validate(state.transaction_type, state.form_data)
        if not validation["complete"]:
            state.form_data["__missing_fields__"] = validation["missing_fields"]
            state.form_data["__question__"] = validation["question"]
            return state
        doc_path = self.doc_agent.generate(state.transaction_type, state.form_data, applicant)
        state.document_path = doc_path
        return state
