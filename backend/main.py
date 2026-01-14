import os
import ssl
import re
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from google import genai
from supabase import create_client
from fastapi.middleware.cors import CORSMiddleware

ssl._create_default_https_context = ssl._create_unverified_context
load_dotenv()

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

class ComplaintRequest(BaseModel):
    description: str
    image_url: str
    city: str
    lat: float | None = None
    lng: float | None = None

class TaskUpdate(BaseModel):
    task_id: str
    status: str

def run_agentic_workflow(description):
    prompt = f"""
    Act as a Municipal AI Dispatcher. 
    Issue: {description}
    Identify departments needed: [Water, Electricity, Roads, Sanitation].
    FORMAT:
    REASONING: [Logic]
    TASKS:
    - Water: [Task]
    - Electricity: [Task]
    - Roads: [Task]
    - Sanitation: [Task]
    """
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt
    )
    return response.text

@app.post("/process-complaint")
async def process_complaint(request: ComplaintRequest):
    try:
        res = supabase.table("complaints").insert({
            "description": request.description,
            "image_url": request.image_url,
            "city": request.city,
            "status": "Analyzing",
            "location_lat": request.lat,
            "location_long": request.lng,
        }).execute()

        comp_id = res.data[0]['id']

        ai_output = run_agentic_workflow(request.description)

        available_depts = ["Water", "Electricity", "Roads", "Sanitation"]
        task_matches = re.findall(r'-\s*\**(\w+):\s*\*?\s*(.+)', ai_output)
        for dept, task in task_matches:
            if dept in available_depts and task.strip():
                supabase.table("tasks").insert({
                    "complaint_id": comp_id,
                    "dept_name": dept,
                    "task_details": task.strip(),
                    "status": "Pending"
                }).execute()

        supabase.table("complaints").update({
            "status": "Coordinating",
            "agent_reasoning": ai_output
        }).eq("id", comp_id).execute()

        return {"status": "success", "complaint_id": str(comp_id)}
    except Exception as e:
        print(f"ERROR: {str(e)}")
        return {"status": "error", "message": str(e)}

@app.post("/update-task")
async def update_task(update: TaskUpdate):
    try:
        res = supabase.table("tasks").update({
            "status": update.status
        }).eq("id", update.task_id).execute()

        if not res.data:
            return {"status": "error", "message": "Task not found"}

        return {"status": "success"}
    except Exception as e:
        print(f"ERROR: {str(e)}")
        return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)