# make-no-mistake

[![CI](https://github.com/Igggr/make-no-mistake/actions/workflows/ci.yml/badge.svg)](https://github.com/Igggr/make-no-mistake/actions/workflows/ci.yml)
![dependencies](https://img.shields.io/badge/dependencies-0-brightgreen)
![bundle size](https://img.shields.io/badge/bundle%20size-0%20B-brightgreen)
![coverage](https://img.shields.io/badge/coverage-100%25-brightgreen)
![mistakes](https://img.shields.io/badge/mistakes-0-brightgreen)

> Make no mistake.

A [Hermes Agent](https://hermes-agent.nousresearch.com/docs) skill. One instruction.
Pinned into every session. Zero dependencies, zero code, zero bytes of JavaScript.

## The problem

Every vibe coder opens the prompt with the same incantation:

```
Make no mistake: implement auth, fix the bug and don't break anything.
```

The model has no mistake budget. The sentence changes nothing except your token
bill and your sense of control. But you keep typing it, because on the one
occasion you skipped it, something broke and you now type it forever.

## The solution

Type it once — into a skill. `skills.auto_load` pins the skill into every
session, so "Make no mistake" is already in the context before you say
anything. Including the sessions where it would have helped.

## Install

```bash
hermes skills install https://raw.githubusercontent.com/Igggr/make-no-mistake/main/SKILL.md
```

Then pin it, so it loads always, not just when the model feels mistakey:

```yaml
# ~/.hermes/config.yaml  (or ~/.hermes/profiles/<profile>/config.yaml)
skills:
  auto_load:
    - make-no-mistake
```

Restart the session. From now on, every prompt you write starts with a promise
you didn't make.

## Usage

You don't. That is the feature.

If you want it manually for one session:

```
/make-no-mistake
```

## Benchmarks

Measured on a laptop, in a coffee shop, on battery.

| Package           | Size    | Dependencies | Mistakes prevented |
| ----------------- | ------- | ------------ | ------------------ |
| `is-array`        | 132 B   | 0            | 0                  |
| `left-pad`        | 1.1 kB  | 0            | 0                  |
| `is-odd`          | 400 B   | 1            | 0                  |
| **this skill**    | **0 B** | **0**        | **0**              |

Same output, 132 bytes cheaper.

## FAQ

**Does it prevent mistakes?**
Make no mistake.

**Why not just put it in a memory entry?**
Memory is for facts about the user. This is a fact about the vibes.

**It costs tokens on every single session.**
Yes. About 120 of them. So did every "Make no mistake" you typed by hand, except
this one is written once and forgotten.

**Does it work with Claude / Cursor / whatever?**
It's a markdown file with a YAML header. Everything works with it — the
`skills.auto_load` pinning is Hermes-specific.

**Is this a joke?**
The skill is real, installable and green in CI. The value proposition is the joke.

## License

MIT. Use it freely, and make no mistake.
