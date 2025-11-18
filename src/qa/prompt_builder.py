from typing import List
from pathlib import Path

PROMPTS_DIR = Path('prompts')

def load_prompt(name: str) -> str:
    p = PROMPTS_DIR / f"{name}.txt"
    if p.exists():
        return p.read_text()
    return ''

def build_prompt(question: str, contexts: List[str]) -> str:
    system = load_prompt('system') or 'You are a helpful assistant.'
    prompt = system + '\n\n'
    for i,c in enumerate(contexts):
        prompt += f"[Context {i+1}]\n{c}\n\n"
    prompt += f"Question: {question}\nAnswer:"
    return prompt
