# Jeeves
Ligthweight agent harness project


# Contents
-   Jeeves.md - System prompt to LLM notifing that it is an agent and how it should act, format requestions, and what tooling it has access to


# Guide
To use this set up, you need to start by creating and enviroment file to store your API key in `.env` in the format:
```
LLM_BASE_URL=SEVER_URL
LLM_API_KEY=paste-your-key-here
LLM_MODEL=DeepSeek-V4.1-Flash-thinking-low
LLM_CONTEXT_WINDOW=100000
```