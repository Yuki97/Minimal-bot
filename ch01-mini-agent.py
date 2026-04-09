"""Teaching snapshot for build/01-simplest-agent.md."""

from pathlib import Path

from openai import OpenAI

BASE_FILE = Path(".openai_base")
KEY_FILE = Path(".openai_key")
MODEL_FILE = Path(".openai_model")

if not BASE_FILE.is_file():
    raise RuntimeError("Missing local base URL file: .openai_base")
if not KEY_FILE.is_file():
    raise RuntimeError("Missing local key file: .openai_key")
if not MODEL_FILE.is_file():
    raise RuntimeError("Missing local model file: .openai_model")

API_BASE = BASE_FILE.read_text(encoding="utf-8").strip()
if not API_BASE:
    raise RuntimeError("Local base file .openai_base is empty")

API_KEY = KEY_FILE.read_text(encoding="utf-8").strip()
if not API_KEY:
    raise RuntimeError("Local key file .openai_key is empty")

MODEL = MODEL_FILE.read_text(encoding="utf-8").strip()
if not MODEL:
    raise RuntimeError("Local model file .openai_model is empty")

client = OpenAI(base_url=API_BASE, api_key=API_KEY)


def chat(messages: list[dict]) -> str:
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.1,
    )
    return response.choices[0].message.content or ""


def main():
    print("Mini Agent (输入 exit 退出)\n")

    messages = [
        {"role": "system", "content": "你是一个有帮助的AI助手。"},
    ]

    while True:
        user_input = input("You: ").strip()
        if not user_input or user_input.lower() in ("exit", "quit"):
            break

        messages.append({"role": "user", "content": user_input})
        reply = chat(messages)
        messages.append({"role": "assistant", "content": reply})
        print(f"\nBot: {reply}\n")


if __name__ == "__main__":
    main()
