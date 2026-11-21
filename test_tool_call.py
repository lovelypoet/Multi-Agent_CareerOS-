
import requests
import json

response = requests.post(
    "http://localhost:11434/api/chat",
    json={
        "model": "qwen3-coder-agent",
        "messages": [
            {
                "role": "user",
                "content": (
                    "Find all Python files in the current project. "
                    "Use the search_files tool."
                )
            }
        ],
        "tools": [
            {
                "type": "function",
                "function": {
                    "name": "search_files",
                    "description": "Search for files in a directory",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "pattern": {"type": "string"},
                            "directory": {"type": "string"}
                        },
                        "required": ["pattern", "directory"]
                    }
                }
            }
        ],
        "stream": False
    },
    timeout=120
)

data = response.json()

print(json.dumps(data, indent=2, ensure_ascii=False))
