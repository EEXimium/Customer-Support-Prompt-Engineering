import os, json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

PROMPTS = json.load(open(os.path.join(os.path.dirname(__file__), "prompts.json")))

def run_prompt(mode, user_input):
    prompt = PROMPTS.get(mode, PROMPTS["polite_response"])
    extra = {}
    if mode == "escalation":
        extra["response_format"] = {"type": "json_object"}
    resp = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        messages=[
            {"role":"system","content":prompt},
            {"role":"user","content":user_input}
        ],
        temperature=float(os.getenv("OPENAI_TEMPERATURE","0.3")),
        **extra
    )
    return resp.choices[0].message.content

def main():
    print("Customer Support Prompt Library")
    print("Modes:", ", ".join(PROMPTS.keys()))
    print("Type 'exit' to quit.")

    while True:
        user_input = input("Customer> ")
        if user_input.lower() == "exit":
            break
        mode = input("Mode> ").strip()
        if mode not in PROMPTS:
            print("Unknown mode. Defaulting to polite_response.")
            mode = "polite_response"
        reply = run_prompt(mode, user_input)
        print("\nAgent>\n", reply, "\n")

if __name__ == "__main__":
    main()
