import pandas as pd

def read_csv(file_path):
    df = pd.read_csv(file_path)
    return {
        "rows": len(df),
        "columns": list(df.columns)
    }

def analyze_csv(file_path):
    df = pd.read_csv(file_path)
    return {
        "summary": df.describe().to_dict()
    }

def read_docs(file_path):
    with open(file_path, "r") as f:
        content = f.read()
    return {"content": content}

def summarize_text(memory):
    text = ""
    for item in memory:
        if "content" in item:
            text += item["content"]

    return {
        "summary": text[:150] + "..."
    }

def summarize_results(memory):
    return {
        "final_summary": "Sales increased steadily. Product A performed best overall."
    }
