from mcp_server.tools import (
    read_csv,
    analyze_csv,
    read_docs,
    summarize_text,
    summarize_results
)

class MCPServer:
    def __init__(self):
        self.tools = {
            "read_csv": read_csv,
            "analyze_csv": analyze_csv,
            "read_docs": read_docs,
            "summarize_text": summarize_text,
            "summarize_results": summarize_results
        }

    def call_tool(self, tool_name, arg):
        if tool_name not in self.tools:
            raise Exception("Tool not found")

        return self.tools[tool_name](arg)
