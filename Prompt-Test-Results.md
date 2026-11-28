# Prompt test results

All three prompts from `Exercises.md` were sent unchanged to OpenAI, once each.
The tested model was `gpt-5.4-nano-2026-03-17`. All responses completed.

## Review

| Exercise | Result | Findings |
| --- | --- | --- |
| 1: Applications | Meets the sample requirements | Erik and Anna were both accepted under the beginner-friendly criteria. Each received a personalized email with a matching decision, reasoning, constructive feedback, and the Admissions Team signature. Email bodies contained 71 and 75 words, below the 120-word limit. |
| 2: Meeting notes | Mostly meets requirements; grounding needs improvement | The response correctly reported no confirmed decisions, left owners and due dates unspecified, and labeled suggested actions as proposed. It kept the deadline change unconfirmed. However, it called website content "blocked" when the notes only mention a content issue. That should be a possible blocker or an open question. |
| 3: Weekly reports | Mostly meets requirements; one inference needs qualification | The response included all three people, preserved Erik's approximate debugging hours and Anna's daily hours, and did not invent weekly totals. It distinguished Anna's explicit absence of blockers from missing information. However, its summary states that requirements ambiguity "is affecting progress"; the source supports describing this as a risk, rather than a confirmed effect. |

The prompts were not edited after this run. The saved responses are the original
API outputs, including the weaknesses above. One run on the supplied samples
does not establish reliability on other inputs or repeated runs.

## Saved outputs and usage

| Exercise | Readable response | Input tokens | Output tokens |
| --- | --- | ---: | ---: |
| 1 | [exercise-1.md](prompt-results/exercise-1.md) | 452 | 348 |
| 2 | [exercise-2.md](prompt-results/exercise-2.md) | 365 | 331 |
| 3 | [exercise-3.md](prompt-results/exercise-3.md) | 432 | 597 |
| Total | | 1,249 | 1,276 |

Raw JSON responses, including token usage and model identifiers, are saved beside
the Markdown responses. Total usage was 2,525 tokens, with no cached input tokens.
Estimated generation cost was **USD 0.0018448**, based on the documented
[model prices](https://developers.openai.com/api/docs/models/gpt-5.4-nano):
USD 0.20 per million input tokens and USD 1.25 per million output tokens.
This is an estimate, not a billing statement.

## Local setup

- The existing course key remains in its original file outside this repository.
  Its contents were not printed or copied into project files.
- `prompt-test.local.json` contains only the key-file path and selected model.
  Git ignores that configuration file, `.env`, and `.env.*`.
- The runner uses Python's standard library and sends requests directly to
  `https://api.openai.com/v1/responses`. No dependency installation is needed.
- Each generation request has an output limit of 1,800 tokens, response storage
  disabled with `store: false`, and no automatic retries. No email is sent.
- Authentication was checked separately using the model-list endpoint. Three
  generation requests were made, with no retries or model fallbacks.

Run local checks without making API requests:

```powershell
python.exe test_prompts.py --check
```

Run the exercise prompts:

```powershell
python.exe test_prompts.py
```

The runner skips exercises with existing JSON responses to avoid duplicate API
usage. Keep these responses as evidence of this run before starting another test.
