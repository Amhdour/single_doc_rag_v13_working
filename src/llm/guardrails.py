def enforce(prompt: str) -> str:
    # Basic guardrail: block certain sensitive keywords
    blocked = ['password','ssn','credit card']
    low = prompt.lower()
    for b in blocked:
        if b in low:
            return 'This request cannot be answered due to sensitive content.'
    return prompt
