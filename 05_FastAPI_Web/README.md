# Stage 5: Web Apps (FastAPI)

Prerequisite: Stage 1; Stage 2 recommended (HanziBox integrates AI).

## Chapters

| # | Chapter |
| --- | --------- |
| 01 | `01_Introduction/` |
| 02 | `02_FastAPI_Basics/` — web basics, first program |
| 03 | `03_HanziBox_Project/` — AI 汉字谜盒: sessions, AI interaction, logging, error handling |

## Dependencies

```bash
uv add fastapi "uvicorn[standard]" openai
```

## Dev server

```bash
uv run uvicorn main:app --reload
```
