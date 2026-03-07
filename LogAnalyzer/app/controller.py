# app/controller.py

import json
from app.tools import (
    detect_error_type,
    suggest_root_cause,
    suggest_debug_steps,
)
from app.agent import LogAgent


class AgentController:
    def __init__(self):
        self.agent = LogAgent()
        self.max_steps = 10

    def execute_tool(self, action: str, args: dict):
        if action == "detect_error_type":
            return detect_error_type(args["log_text"])

        if action == "suggest_root_cause":
            return suggest_root_cause(args["error_type"])

        if action == "suggest_debug_steps":
            return suggest_debug_steps(args["error_type"])

        return {"error": "Unknown tool"}

    def run(self, log_text: str):
        self.agent.add_user_message(log_text)

        for step in range(self.max_steps):
            reply = self.agent.call_llm()

            try:
                data = json.loads(reply)
            except json.JSONDecodeError:
                print("Invalid JSON received. Retrying...")
                continue

            # ---- Final Answer ----
            if "final_answer" in data:
                return data["final_answer"]

            # ---- Tool Execution ----
            if "action" in data and "args" in data:
                result = self.execute_tool(data["action"], data["args"])

                observation = json.dumps({
                    "observation": result
                })

                self.agent.add_assistant_message(reply)
                self.agent.add_user_message(observation)

                continue

        return {"error": "Max steps exceeded"}