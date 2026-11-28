"""Run the three course prompts once each, with no automatic retries.

Run `python test_prompts.py --check` for local checks without API usage.
Run `python test_prompts.py` to save responses under prompt-results/.
The ignored prompt-test.local.json points to the existing local key file.
"""

import argparse
import json
import os
from pathlib import Path
import re
import urllib.error
import urllib.request


ROOT = Path(__file__).resolve().parent


def read_prompts(text):
    blocks = re.findall(
        r"(?ms)^### Your Prompt\s*\n```text[^\n]*\n(.*?)^```", text
    )
    if len(blocks) != 3:
        raise ValueError("Expected three completed prompts in Exercises.md.")
    prompts = []
    for block in blocks:
        if not block.startswith("SYSTEM:\n"):
            raise ValueError("A prompt is missing its SYSTEM role.")
        system, user = block.removeprefix("SYSTEM:\n").split("\nUSER:\n", 1)
        if not system.strip() or not user.strip():
            raise ValueError("A prompt role is empty.")
        prompts.append([
            {"role": "system", "content": system.strip()},
            {"role": "user", "content": user.strip()},
        ])
    return prompts


def output_text(response):
    return "\n\n".join(
        part["text"]
        for item in response.get("output", [])
        if item.get("type") == "message"
        for part in item.get("content", [])
        if part.get("type") == "output_text"
    )


def read_key(config):
    if config.get("key_file"):
        text = Path(config["key_file"]).read_text(encoding="utf-8-sig")
        keys = set(re.findall(r"(?<![A-Za-z0-9_-])sk-[A-Za-z0-9_-]{20,}", text))
        if len(keys) != 1:
            raise ValueError("The configured file must contain exactly one distinct key.")
        return keys.pop()
    key = os.environ.get("OPENAI_API_KEY", "").strip()
    if not key:
        raise ValueError("No key file configured and OPENAI_API_KEY is not set.")
    return key


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    prompts = read_prompts((ROOT / "Exercises.md").read_text(encoding="utf-8-sig"))
    if args.check:
        assert "Name: Erik Johansson" in prompts[0][1]["content"]
        assert "Project meeting - Monday" in prompts[1][1]["content"]
        assert "Worked ~8h/day." in prompts[2][1]["content"]
        assert all(len(p) == 2 for p in prompts)
        sample = {"output": [
            {"type": "reasoning"},
            {"type": "message", "content": [
                {"type": "output_text", "text": "First"},
                {"type": "output_text", "text": "Second"},
            ]},
        ]}
        assert output_text(sample) == "First\n\nSecond"
        try:
            read_prompts("No completed prompts here.")
        except ValueError:
            pass
        else:
            raise AssertionError("Missing prompts must be rejected.")
        print("PASS: all three prompt pairs, sample inputs, response extraction, invalid input.")
        return

    config_file = ROOT / "prompt-test.local.json"
    config = json.loads(config_file.read_text(encoding="utf-8-sig")) if config_file.exists() else {}
    key = read_key(config)
    model = config.get("model", "gpt-5.4-nano")
    results = ROOT / "prompt-results"
    results.mkdir(exist_ok=True)
    for number, messages in enumerate(prompts, 1):
        json_file = results / f"exercise-{number}.json"
        if json_file.exists():
            print(f"Exercise {number}: saved response already exists; no API call made.")
            continue
        payload = {
            "model": model, "input": messages,
            "max_output_tokens": 1800, "store": False,
        }
        request = urllib.request.Request(
            "https://api.openai.com/v1/responses",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=90) as response:
                result = json.load(response)
        except urllib.error.HTTPError as error:
            raise SystemExit(f"Exercise {number}: HTTP {error.code}. Stopped; no retry.") from None
        except (urllib.error.URLError, TimeoutError):
            raise SystemExit(f"Exercise {number}: connection failed. Stopped; no retry.") from None
        # Save immediately so a later run cannot silently repeat a paid request.
        json_file.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
        text = output_text(result)
        usage = result.get("usage", {})
        report = (
            f"# Exercise {number}: model response\n\n"
            f"Model: {result.get('model', model)}\n\n"
            f"Status: {result.get('status')}\n\n"
            f"Input tokens: {usage.get('input_tokens')}; output tokens: {usage.get('output_tokens')}\n\n"
            f"{text}\n"
        )
        (results / f"exercise-{number}.md").write_text(report, encoding="utf-8")
        print(f"Exercise {number}: {result.get('status')}; tokens: {usage.get('total_tokens')}; saved.")
        if result.get("status") != "completed" or not text.strip():
            raise SystemExit("Response incomplete or empty. Saved for review; no automatic retry.")


if __name__ == "__main__":
    main()
