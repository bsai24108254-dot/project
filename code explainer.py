from groq import Groq

client = Groq(api_key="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")


def explain_code(code, detail_level="simple"):
    if detail_level == "simple":
        prompt = f"""Explain this code in very simple words that a beginner can understand.
Break it down line by line if needed.

Code:
{code}"""

    elif detail_level == "detailed":
        prompt = f"""Give a detailed technical explanation of this code:
- What it does overall
- Explain each line or block
- Mention any important concepts used
- Point out any potential issues or improvements

Code:
{code}"""

    elif detail_level == "summary":
        prompt = f"""Give a one paragraph summary of what this code does.
Keep it short and simple.

Code:
{code}"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are an expert programming teacher who explains code clearly."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=2048
    )

    return response.choices[0].message.content


def main():
    print("=" * 50)
    print("        AI Code Explainer (Groq Free)")
    print("=" * 50)
    print("Paste your code, AI will explain it!\n")

    while True:
        print("Options:")
        print("1. Explain code (simple)")
        print("2. Explain code (detailed)")
        print("3. Summarize code")
        print("4. Quit")

        choice = input("\nChoose (1/2/3/4): ").strip()

        if choice == "4":
            print("Goodbye!")
            break

        if choice not in ["1", "2", "3"]:
            print("Invalid choice!\n")
            continue

        print("\nPaste your code below.")
        print("When done, type 'END' on a new line and press Enter:")

        code_lines = []
        while True:
            line = input()
            if line.strip() == "END":
                break
            code_lines.append(line)

        code = "\n".join(code_lines)

        if not code.strip():
            print("No code entered!\n")
            continue

        if choice == "1":
            detail = "simple"
        elif choice == "2":
            detail = "detailed"
        else:
            detail = "summary"

        print("\nAI: Analyzing your code...")
        print("-" * 50)

        try:
            explanation = explain_code(code, detail)
            print(f"\n{explanation}\n")
            print("-" * 50)
        except Exception as e:
            print(f"Error: {e}\n")

        again = input("Explain another code? (yes/no): ").strip().lower()
        if again != "yes":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()