from agent.planner import Planner
from agent.executor import Executor

def main():
    goal = "Analyze the sales CSV and give insights"
    file_path = "data/sales.csv"

    planner = Planner()
    executor = Executor()

    plan = planner.create_plan(goal)
    results = executor.execute(plan, file_path)

    print("\n✅ FINAL OUTPUT")
    for r in results:
        print(r)

if __name__ == "__main__":
    main()
