from src.utils.pii import redact

def test_redact_email_phone():
    t = 'Contact me at foo@example.com or +1234567890'
    r = redact(t)
    assert '[REDACTED_EMAIL]' in r and '[REDACTED_PHONE]' in r
