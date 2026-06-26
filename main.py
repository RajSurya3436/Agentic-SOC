from fastapi import FastAPI
from agent import app as soc_agent

api = FastAPI()

@api.get("/")
def home():
    return {"status": "SOC Agent is running"}

@api.post("/run")
def run_agent():
    result = soc_agent.invoke({
        "alerts": [],
        "current_index": 0,
        "report": ""
    })
    return {"status": "Agent completed", "alerts_processed": result["current_index"]}