<h1 align="center">🛒 AI_process — Multilingual Amazon Listing Generator</h1>

<p align="center">
  <b>A PyQt5 desktop app that generates multilingual e-commerce product listings (title, bullet points, search terms, description) with an LLM agent</b><br>
  <em>Cross-border e-commerce · 6 target languages · LangChain + Volcengine Ark (Doubao) · sensitive-word filtering</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/PyQt5-GUI-41CD52?logo=qt&logoColor=white" alt="PyQt5">
  <img src="https://img.shields.io/badge/LangChain-Agent-1C3C3C?logo=chainlink&logoColor=white" alt="LangChain">
  <img src="https://img.shields.io/badge/LLM-Volcengine_Ark-6C3CFF?logoColor=white" alt="Volcengine Ark">
</p>

<p align="center">
  <b>English</b> | <a href="README_zh.md">中文文档</a>
</p>

---

## What is AI_process?

**AI_process** (Yamaji Multilingual Listing Generator) is a **PyQt5 desktop application** for cross-border e-commerce sellers. Given a product's basic information, it uses a large-language-model agent to generate marketplace-ready **listing content in six languages** — French, German, English, Spanish, Italian, and Dutch — including an optimized **title**, **bullet points (five-point description)**, **search terms (backend keywords)**, and **long description**, with built-in **sensitive/brand-word filtering**, character counting, and one-click copy. The GUI is fully implemented (a 513-line Fusion-styled main window with seven functional zones); the LangChain + Volcengine Ark (Doubao) agent layer provides the OpenAI-compatible LLM wiring.

## ✨ Key Features

- 🖥️ **Complete PyQt5 desktop GUI** — a single Fusion-styled window organized into 7 zones: AI endpoint settings, control bar, product info, keyword research data, sensitive-word filter, action buttons, and generated results.
- 🌍 **Six-language listing generation** — French / German / English / Spanish / Italian / Dutch, targeting European Amazon marketplaces from one product input.
- 🧩 **Structured listing output** — search terms, title, bullet points, and long description, each with character-count display and copy buttons (marketplace field limits in mind).
- 🚫 **Sensitive-word filtering** — an editable exclusion list strips brand names and promotional phrases that violate marketplace policies.
- 🔌 **LangChain + OpenAI-compatible LLM** — a `DoubaoChatAgent` built on `langchain_openai.ChatOpenAI`, reading credentials from `config.json` and pointing at the Volcengine Ark (`https://ark.cn-beijing.volces.com/api/v3`) Doubao endpoint.
- 🎨 **Self-contained UI component system** — reusable `section()` / `label()` / `text_area()` / `btn()` helpers give a consistent cross-platform (Windows/macOS/Linux) look, with an MVC-style separation between the UI layer and the agent layer.

## 🚀 Quick Start

```bash
git clone https://github.com/77hu/AI_process.git
cd AI_process

pip install PyQt5 langchain langchain-openai

# put your Volcengine Ark credentials into config.json (see below)
python main.py
```

### Configuration (`config.json`)

```json
{
  "api_key": "YOUR_VOLCENGINE_API_KEY_HERE",
  "endpoint_url": "doubao-seed-2-0-pro-260215",
  "model": "URL：https://ark.cn-beijing.volces.com/api/v3"
}
```

> ⚠️ Keep `config.json` out of version control (add it to `.gitignore`) — it holds your API key.

## 🏗️ Architecture

```
main.py (entry, 17 lines)
   ├── ui/main_window.py    # 513-line PyQt5 GUI, 7 functional zones
   │     ├── AI endpoint settings (API key / endpoint / model)
   │     ├── Control bar (category code, load/save/new, language selector)
   │     ├── Product info (title / description / color / size / category / image)
   │     ├── Keyword data (4 columns: traffic / title / duplicate / ASIN words)
   │     ├── Sensitive-word filter (editable multi-line list)
   │     ├── Actions (generate search terms / one-click title + bullets)
   │     └── Results (search terms / title / bullets / description + char counts)
   ├── ui/AI_model.py       # DoubaoChatAgent — LangChain + ChatOpenAI wiring
   └── config.json          # Volcengine Ark API credentials
```

## 🛠️ Tech Stack

`Python 3.9+` · `PyQt5` (desktop GUI) · `LangChain` / `langchain-openai` · Volcengine Ark (Doubao) via an OpenAI-compatible endpoint — LLM content generation, cross-border e-commerce, Amazon listing optimization, multilingual copywriting, prompt engineering.

## ⚠️ Current Status & Known Limitations

This is a working desktop shell with the LLM layer scaffolded:

1. `ui/AI_model.py` is a skeleton — `config_path` must be defined before use, and the full agent call still needs fleshing out.
2. GUI action buttons are not yet bound to the agent methods (wiring in progress).
3. `config.json` should be added to `.gitignore` before committing real credentials.

The GUI, layout, filtering logic, and result rendering are complete and runnable; the remaining work is connecting the buttons to a finished agent prompt chain.

## 📄 License

For learning and research purposes. © [77hu](https://github.com/77hu)

---

<p align="center">
  <sub><a href="README_zh.md">中文文档：完整界面说明、时间表与开发细节</a></sub>
</p>
