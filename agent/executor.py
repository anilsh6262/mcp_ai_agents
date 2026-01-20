from agent.memory import Memory
from mcp_server.server import MCPServer

class Executor:
    def __init__(self):
        self.memory = Memory()
        self.server = MCPServer()

    def execute(self, plan, file_path=None):
        for step in plan:
            print(f"➡ Executing: {step}")

            if step == "read_csv":
                result = self.server.call_tool(step, file_path)

            elif step == "analyze_csv":
                result = self.server.call_tool(step, file_path)

            elif step == "read_docs":
                result = self.server.call_tool(step, file_path)

            elif step == "summarize_text":
                result = self.server.call_tool(step, self.memory.get_all())

            elif step == "summarize_results":
                result = self.server.call_tool(step, self.memory.get_all())

            else:
                result = {"error": "Unknown step"}

            self.memory.add(result)

        return self.memory.get_all()
