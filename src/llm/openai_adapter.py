import os
import openai
from typing import Generator

class OpenAILLM:
    def __init__(self, api_key: str | None = None, model: str = 'gpt-4o-mini'):
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        self.model = model
        if self.api_key:
            openai.api_key = self.api_key

    def generate(self, prompt: str, stream: bool = False):
        if not self.api_key:
            return 'SIMULATED_ANSWER: ' + prompt[:500]
        if not stream:
            resp = openai.ChatCompletion.create(model=self.model, messages=[{'role':'user','content':prompt}])
            return resp['choices'][0]['message']['content']
        # streaming (generator)
        for chunk in openai.ChatCompletion.create(model=self.model, messages=[{'role':'user','content':prompt}], stream=True):
            if 'choices' in chunk:
                for c in chunk['choices']:
                    if 'delta' in c and 'content' in c['delta']:
                        yield c['delta']['content']
