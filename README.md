# 🛎️ Customer Support Prompt Engineering

A lightweight **customer support assistant** built with **prompt engineering** and the **OpenAI API**.  
This project demonstrates how different prompting strategies can generate tailored responses for real-world support use cases.

---

## ✨ Features

- **Polite responses** – rephrase customer messages in a polite and empathetic tone.  
- **Concise answers** – strip unnecessary details for quick resolution.  
- **FAQ answering** – simulate a knowledge-base powered bot.  
- **Escalation handling** – recognize when to forward to a human agent.  
- **Tone matching** – adjust style to mirror the customer's tone.  
- **Ticket summarization** – compress long support tickets into key points.  
- **Few-shot refund handling** – specialized prompt with examples to issue refund responses.

---

## 🏗️ Tech Stack

- **Python 3.11+**  
- **OpenAI API** (`openai` Python client)  
- CLI-based interaction (`app/cli.py`)  
- Prompt engineering techniques: zero-shot, few-shot, role prompting  

---

## 🚀 Quick Start

### 1 · Clone & Setup
```bash
git clone https://github.com/<your-username>/customer-support-prompt-engineering.git
cd customer-support-prompt-engineering
python -m venv .venv
source .venv/bin/activate  # (Windows: .venv\Scripts\activate)
pip install -r requirements.txt
```

### 2 · Configure API Key
Create a `.env` file in the project root:
```env
OPENAI_API_KEY=sk-xxxx
OPENAI_MODEL=gpt-4o-mini
```

### 3 · Run CLI
```bash
python -m app.cli
```

---

## 💬 Example Session
```
Customer Support Prompt Library
Modes: polite_response, concise_response, faq_answering, escalation, tone_match, summarize_ticket, few_shot_refund
Type 'exit' to quit.

Customer> polite_response
Mode> hi, my order is late
Bot> I’m very sorry for the delay! Let me check your order status and make sure it reaches you as soon as possible.
```

---

## 📂 Project Structure
```
customer-support-prompt-engineering/
│── app/
│   ├── cli.py              # CLI entry point
│   ├── prompts.py          # Prompt templates
│   └── __init__.py
│── .env.example            # Sample env file
│── requirements.txt
│── README.md
```

---

## 🎯 Why This Project?
This project demonstrates **practical applications of prompt engineering** for NLP,  
making it relevant for **customer support automation**, **AI assistants**, and **enterprise NLP solutions**.

---

## 📜 License
This project is licensed under the **MIT License**.
