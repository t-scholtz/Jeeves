# This file calls the LLM and handles loading the spefic API from the system

import os
import sys
import urllib.error
import urllib.request
import json
from pathlib import Path

ENV_FILE = Path(__file__).with_name(".env")
    
model_url = None
model_api = None
model_name = None

def load_env():
    global model_url, model_api, model_name
    model_env = {}
    if ENV_FILE.exists():
        for line in ENV_FILE.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                model_env[k.strip()] = v.strip().strip('"').strip("'")
    for k in ("LLM_BASE_URL", "LLM_API_KEY", "LLM_MODEL", "LLM_CONTEXT_WINDOW"):
        if os.environ.get(k):
            model_env[k] = os.environ[k]
    model_url = model_env.get("LLM_BASE_URL", "")
    model_api = model_env.get("LLM_API_KEY", "")
    model_name = model_env.get("LLM_MODEL", "")
    if not model_url or "SEVER_URL" in model_url:
        sys.exit(f"Set LLM_BASE_URL in {ENV_FILE}")
    if not model_api or model_api == "paste-your-key-here":
        sys.exit(f"Set LLM_API_KEY in {ENV_FILE}")
    if not model_name:
        sys.exit(f"Set LLM_MODEL in {ENV_FILE}")

def call_llm(prompt):
    url = model_url.rstrip("/") + "/chat/completions"
    body = json.dumps({"model": model_name, "messages": [{"role": "user", "content": prompt}], "max_tokens": 8000}).encode()
    req = urllib.request.Request(url, data=body, method="POST", headers={
            "Authorization": f"Bearer {model_api}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        })
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            return json.loads(r.read().decode())["choices"][0]["message"]["content"]
    except urllib.error.HTTPError as e:
        detail = e.read().decode(errors="replace")[:2000]
        raise RuntimeError(f"HTTP {e.code} from {model_url}: {detail}") from None
    except urllib.error.URLError as e:
        raise RuntimeError(f"Could not reach {model_url}: {e.reason}") from None



#TODO - loads the total context size of the target LLM, and uses a set of ratios to limit of much context is used for different taks
system_prompt_ratio = 0.1
memory_ratio = 0.2
user_prompt_ratio = 0.2
reserved_response_ratio = 0.5
def calc_context_ratios():
    pass

if __name__ == "__main__":
    load_env()
    print("Env loaded")
    print("Asked: \"Did you recive this message\" - Reponse: " + call_llm("This is a test message to check the API key works, please confirm message received"))