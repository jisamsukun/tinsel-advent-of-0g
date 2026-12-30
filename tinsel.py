"""Tinsel - a small agent with memory, built during Advent of 0G (Dec 2026).

Runs on 0GM-2.0 via pc.0g.ai. The model remembers across sessions on its
own: no database, no vector store, no memory code in this repo. Tinsel
tracks my projects (MPC Unity daily routine, Daily Useless stickman
reels, house renovation) and can save reminders through a local tool.

Usage:
    export PC_0G_API_KEY=...        # your pc.0g.ai key, never commit it
    python3 tinsel.py "What was my Christmas wish?"
    python3 tinsel.py "Save a reminder for tomorrow morning: run the MPC routine"
"""
import json
import os
import sys
import urllib.request

BASE_URL = "https://router-api.0g.ai/v1"
MODEL = "0gm-2.0"
# Campaign header required by Advent of 0G on every call.
HEADERS = {"Content-Type": "application/json",
           "X-0G-Source-Id": "advent-of-0g"}

TOOLS = [{
    "type": "function",
    "function": {
        "name": "save_project_reminder",
        "description": "Save a reminder tied to one of my remembered projects "
                       "(MPC Unity daily routine, Daily Useless stickman "
                       "reels, house renovation, Advent of 0G)",
        "parameters": {
            "type": "object",
            "properties": {
                "project": {"type": "string"},
                "reminder": {"type": "string"},
                "when": {"type": "string"},
            },
            "required": ["project", "reminder", "when"],
        },
    },
}]


def call(messages, tools=None):
    body = {"model": MODEL, "messages": messages, "max_tokens": 600}
    if tools:
        body["tools"] = tools
        body["tool_choice"] = "auto"
    req = urllib.request.Request(
        BASE_URL + "/chat/completions",
        data=json.dumps(body).encode(),
        headers={**HEADERS,
                 "Authorization": "Bearer " + os.environ["PC_0G_API_KEY"]})
    with urllib.request.urlopen(req, timeout=300) as resp:
        return json.loads(resp.read())


def save_project_reminder(project, reminder, when):
    path = os.path.join(os.path.dirname(__file__), "reminders.json")
    items = json.load(open(path)) if os.path.exists(path) else []
    items.append({"project": project, "reminder": reminder, "when": when})
    json.dump(items, open(path, "w"), indent=2)
    return {"saved": True, "reminders": items}


def main(prompt):
    messages = [
        {"role": "system",
         "content": "You are Tinsel, a cheerful helper who keeps track of "
                    "my projects. Use your tools when I ask you to save "
                    "something."},
        {"role": "user", "content": prompt},
    ]
    data = call(messages, TOOLS)
    msg = data["choices"][0]["message"]
    tool_calls = msg.get("tool_calls") or []
    if not tool_calls:
        print(msg.get("content", ""))
        return
    messages.append({"role": "assistant", "content": msg.get("content"),
                     "tool_calls": tool_calls})
    for tc in tool_calls:
        args = json.loads(tc["function"]["arguments"] or "{}")
        result = save_project_reminder(**args)
        print("ran", tc["function"]["name"], args, "->", result)
        messages.append({"role": "tool", "tool_call_id": tc["id"],
                         "content": json.dumps(result)})
    print(call(messages, TOOLS)["choices"][0]["message"].get("content", ""))


if __name__ == "__main__":
    main(" ".join(sys.argv[1:]) or "What was my Christmas wish?")
