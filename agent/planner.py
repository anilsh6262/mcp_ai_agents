class Planner:
    def create_plan(self, goal: str):
        goal = goal.lower()

        if "csv" in goal or "sales" in goal:
            return [
                "read_csv",
                "analyze_csv",
                "summarize_results"
            ]

        if "document" in goal or "docs" in goal:
            return [
                "read_docs",
                "summarize_text"
            ]

        return ["unknown_task"]
