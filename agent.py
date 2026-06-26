from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, END
from typing import TypedDict, List
from sheets_tool import read_alerts, write_incident
from gmail_tool import send_alert_email
from memory_tool import is_duplicate, store_incident

# Define the agent state
class SOCState(TypedDict):
    alerts: List[List[str]]
    current_index: int
    report: str

llm = ChatOllama(model="llama3.2:3b")

# Node 1: Read alerts from sheet
def read_node(state: SOCState):
    alerts = read_alerts()
    alerts = alerts[1:]  # skip header row
    return {"alerts": alerts, "current_index": 0}

# Node 2: Analyse and classify alert
def analyse_node(state: SOCState):
    idx = state["current_index"]
    alert = state["alerts"][idx]

    # Skip if already processed
    if is_duplicate(alert[0]):
        print(f"Skipping {alert[0]} - already processed")
        return {"report": "SKIP"}

    prompt = f"""You are a SOC analyst. Analyse this security alert and respond in this exact format:
SEVERITY: HIGH or MEDIUM or LOW
SUMMARY: one sentence summary including the source IP address
ACTION: one recommended action

Alert details:
- Alert ID: {alert[0]}
- Type: {alert[1]}
- Source IP: {alert[2]}
- Description: {alert[3]}"""

    response = llm.invoke(prompt)
    return {"report": response.content}

# Node 3: Write incident to sheet
def write_node(state: SOCState):
    idx = state["current_index"]
    alert = state["alerts"][idx]

    # If duplicate, just move to next alert
    if state["report"] == "SKIP":
        return {"current_index": idx + 1}

    report = state["report"]
    lines = report.strip().split("\n")
    severity, summary, action = "UNKNOWN", "N/A", "N/A"

    for line in lines:
        if line.startswith("SEVERITY:"):
            severity = line.replace("SEVERITY:", "").strip()
        elif line.startswith("SUMMARY:"):
            summary = line.replace("SUMMARY:", "").strip()
        elif line.startswith("ACTION:"):
            action = line.replace("ACTION:", "").strip()

    write_incident(alert[0], severity, summary, action)
    store_incident(alert[0], severity, summary, action)

    if "HIGH" in severity:
        try:
            send_alert_email(alert[0], severity, summary, action)
            print(f"High severity alert! Email sent for {alert[0]}")
        except Exception as e:
            print(f"Email failed for {alert[0]}: {e} - continuing...")

    return {"current_index": idx + 1}
# Decide whether to continue or stop
def should_continue(state: SOCState):
    if state["current_index"] < len(state["alerts"]):
        return "analyse"
    return END

# Build the graph
graph = StateGraph(SOCState)
graph.add_node("read", read_node)
graph.add_node("analyse", analyse_node)
graph.add_node("write", write_node)

graph.set_entry_point("read")
graph.add_edge("read", "analyse")
graph.add_edge("analyse", "write")
graph.add_conditional_edges("write", should_continue, {
    "analyse": "analyse",
    END: END
})

app = graph.compile()

# Run the agent
if __name__ == "__main__":
    print("SOC Agent starting...")
    result = app.invoke({"alerts": [], "current_index": 0, "report": ""})
    print("SOC Agent done!")