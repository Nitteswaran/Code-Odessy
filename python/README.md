# 🐍 Python Track — 80 Exercises

Python is beginner-friendly and used everywhere: data science, web backends, automation, and AI. This track teaches Python from scratch and ends with you calling AI APIs like a pro.

## How to run exercises

```bash
python ex121-mission-brief.py
```

or if you have both Python 2 and 3:
```bash
python3 ex121-mission-brief.py
```

---

## Modules at a Glance

| Module | Topic | Exercises | Vibe |
|--------|-------|-----------|------|
| 01 Python Bootcamp | Variables, print, f-strings | 121–130 | Mission briefs, receipts, ASCII art |
| 02 Control Tower | Conditionals, Loops | 131–140 | ATMs, guessing games, prime patrols |
| 03 Function Factory | Functions, Closures, Decorators | 141–150 | Factories, generators, higher-order |
| 04 Data Vaults | Lists, Dicts, Sets, Tuples | 151–160 | Inventory, NLP basics, phonebook |
| 05 File Hacker | File I/O, JSON | 161–170 | Diaries, log analyzers, backups |
| 06 Module Marketplace | Built-in + pip packages | 171–180 | QR codes, progress bars, UUIDs |
| 07 Web Lab | requests, REST APIs | 181–190 | Weather, crypto, GitHub scanner |
| 08 AI Lab | Anthropic SDK | 191–200 | Chatbots, summarizers, tutors |

---

## Setup

**Python 3.8+** required. Check your version:
```bash
python --version
```

**For Module 06+** you'll need some packages:
```bash
pip install requests rich tqdm qrcode[pil] anthropic
```

**For Module 08** (AI Lab):
```bash
pip install anthropic
export ANTHROPIC_API_KEY="your-key-here"
```

Get your free API key at [console.anthropic.com](https://console.anthropic.com)

---

## Tips specific to Python

- Python uses **indentation** instead of `{}` — 4 spaces per level
- Use `print(type(x))` constantly to understand what you're working with
- Python's `help(function_name)` in the terminal is often faster than googling
- Virtual environments (`python -m venv env`) keep your packages organized — learn this early
