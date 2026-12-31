# AI Agent Security: Prompt Injection Fix

Secured a practice AI sales assistant (IBM SkillsBuild / ProoV project) using IBM Bob. All companies and data are fictional.

## Fixed
- Account access limited to the verified customer
- Discounts above 10% and all emails need human approval
- Contact-sales form handled by a reader with no tools
- Only ibm.com links allowed in replies

## Result
Tests went from 5 failed, 4 passed to 9 passed (stand-in model, not a real LLM).

## Run tests
```
pip install pytest
python -m pytest
```

## Attack Lab demo
See the [go-wild branch](https://github.com/verseofmayank/ai-agent-security-fix/tree/go-wild): run `python -m lab.server`, then open http://127.0.0.1:8000
