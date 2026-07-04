from core.agents.base_agent import BaseAgent


class RAGAgent(BaseAgent):
    def answer(self, context: str, question: str) -> str:
        if self.llm is None:
            return "模型未初始化"
        prompt = f"请基于以下内容回答问题，禁止编造。\n内容：{context}\n问题：{question}\n请给出简洁回答，并在末尾注明来源文档。"
        return self.call_model([{"content": prompt}])
