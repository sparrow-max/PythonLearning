# Stage 2: AI Applications

Prerequisite: Stage 1.

## Chapters

| # | Chapter |
| --- | --------- |
| 01 | `01_Overview/` |
| 02 | `02_LLM_Deployment/` — Ollama local, DeepSeek official API |
| 03 | `03_LLM_Calling/` — network basics, HTTP, Apifox, calling models from code |
| 04 | `04_Prompt_Engineering/` |
| 05 | `05_Streamlit_Basics/` — intro, basic usage, page config |
| 06 | `06_ChatApp_Project/` — Streamlit AI chat: layout, messages, streaming, sidebar, session management, file I/O |

## Dependencies

```bash
uv add openai streamlit python-dotenv
```

## Environment

API keys go in `.env` (gitignored), loaded with `python-dotenv`. Local models via Ollama.
