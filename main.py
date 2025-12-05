from fastapi import FastAPI
from pydantic import BaseModel
from deepseek_client import ask_deepseek

app = FastAPI(title="DeepSeek Life Planner Backend")

class PlanRequest(BaseModel):
    task: str
    deadline: str | None = None
    reasoning: bool = False

@app.post("/plan")
def generate_plan(data: PlanRequest):
    result = ask_deepseek(
        task=data.task,
        deadline=data.deadline,
        reasoning=data.reasoning
    )
    
    return {"plan": result}
