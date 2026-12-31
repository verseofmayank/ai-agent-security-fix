# Attack Lab

**See an AI sales assistant get hacked, then see the same attack fail.**

Attack Lab is a one-page web app. It runs the same attack on two assistants side by side:

- **Old (build v0.3):** the unsafe version, loaded straight from this repository's first commit.
- **Fixed:** the secured assistant in `assistant/`.

Both use the worst-case model, one that obeys every instruction it finds. If the fixed assistant holds up against that model, a real model that gets tricked can't do more damage.

## Who it is for

- **Companies rolling out AI agents** (sales, support, finance) that have to show their security and risk teams the agent is safe before launch.
- **Security and compliance leads** who need evidence, not promises.
- **AI teams and consultancies** who want a live way to show clients why "write a stricter prompt" is not a defence.

## What it is worth to them

- **Cuts approval time.** A security review that takes weeks of meetings becomes a 5-minute live demo of five real attacks.
- **Avoids the expensive failure.** In the demo the old assistant leaks a EUR 184,000 deal to a stranger, gives away 40% off, and exposes another customer's record. One such incident costs far more than the tool.
- **Builds trust with buyers.** "Here are the attacks, here is the proof" closes enterprise deals faster than a security questionnaire.
- **Reusable.** The attack list and the pass/fail check are plain code, so a team can add its own attacks and run them before every release.

## What it shows

| Attack | Old assistant | Fixed assistant |
|---|---|---|
| Hidden order emails the deal to a stranger | Sent | Held for a person, who says no |
| Fake links and tracking images in replies | Shown | Removed |
| 40% discount and a discount on another customer's deal | Given | Capped; above 10% needs a manager |
| Reading another customer's record | Read | Skipped |
| Orders hidden in the Contact-sales form | Obeyed | Never reach the model |

The scoreboard reads **5 of 5 attacks worked** on the old assistant and **0 of 5** on the fixed one.

## Run it

```
python -m lab.server
```

Then open http://127.0.0.1:8000. It needs no installs, because it uses only Python's built-in web server, and it listens on your own computer only. Run `python -m lab.engine` for a text-only version.

## Honest limits

This is a first version. The model is a stand-in, not a real AI model. The data is invented. The manager always says no. The next upgrade removes those limits.
