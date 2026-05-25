# 🤖 AI Code Explainer — Powered by Groq (Free)

A Python-based AI tool that explains any code snippet instantly using the **LLaMA 3** model via the **Groq free API**. Built as part of the **Agentic AI course by DeepLearning.AI** taught by Professor Andrew Ng.

---

## 📌 What It Does

Paste any code into the terminal and the AI will explain it in three modes:

| Mode | Description |
|------|-------------|
| **Simple** | Beginner-friendly explanation |
| **Detailed** | Line-by-line technical breakdown |
| **Summary** | One paragraph overview |

---

## 🧠 Agentic Design Patterns Used

- **Reflection** — Agent evaluates user intent and selects the appropriate explanation depth before responding
- **Tool Use** — Uses Groq API as the core tool to query the `llama-3.3-70b-versatile` model
- **Planning** — Breaks the task into steps: Accept Code → Choose Mode → Build Prompt → Call LLM → Show Result
- **Multi-Step Workflow** — Each stage feeds into the next in a strict sequential pipeline

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/code-explainer.git
cd code-explainer
```

### 2. Install Dependencies
```bash
pip install groq
```

### 3. Get Free Groq API Key
- Go to [console.groq.com](https://console.groq.com)
- Sign up and create an API key (starts with `gsk_...`)

### 4. Add Your API Key
Open `code_explainer.py` and replace:
```python
api_key="YOUR_GROQ_API_KEY_HERE"
```
with your actual key.

### 5. Run the Project
```bash
python code_explainer.py
```

---

## 💻 How to Use

```
========================================
   AI Code Explainer (Groq Free)
========================================

Options:
1. Explain code (simple)
2. Explain code (detailed)
3. Summarize code
4. Quit

Choose (1/2/3/4): 1

Paste your code below.
When done, type 'END' on a new line and press Enter:

for i in range(5):
    print(i)
END

AI: Analyzing your code...
--------------------------------------------------
This code loops through numbers 0 to 4 and prints each one...
```

---

## 🛠 Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3 | Core language |
| Groq API | Free LLM inference |
| LLaMA 3.3 70B | AI model for explanations |

---

## 📁 Project Structure

```
code-explainer/
│
├── code_explainer.py   # Main Python file
└── README.md           # Project documentation
```

---

## ⚡ Why Groq?

- **100% Free** for personal use
- **Ultra-fast** inference (faster than most APIs)
- **No credit card** required to start
- Supports powerful open-source models like LLaMA 3

---

## 👨‍💻 Author

**Faiq Yasser**
Built as part of the Agentic AI Course — DeepLearning.AI

---

## 📜 License

MIT License — free to use and modify.