from typing import List
from .prompt_builder import build_prompt
from src.llm.openai_adapter import OpenAILLM
from src.llm.guardrails import enforce

class Reader:
    def __init__(self, llm=None):
        self.llm = llm or OpenAILLM()

    def generate(self, prompt: str, stream: bool = False):
        p = enforce(prompt)
        return self.llm.generate(p, stream=stream)

    def answer(self, question: str, contexts: List[str]) -> str:
        prompt = build_prompt(question, contexts)
        return self.generate(prompt, stream=False)
