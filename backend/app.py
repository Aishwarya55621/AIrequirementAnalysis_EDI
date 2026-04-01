from fastapi import FastAPI
from pydantic import BaseModel
from chains.project_pipeline import run_pipeline

app = FastAPI()

# class UserInput(BaseModel):
#     input: str
class UserInput(BaseModel):
    idea: str
    domain: str
    target_users: str
    budget: str
    platform: str

@app.get("/")
def home():
    return {"message": "AI Requirements Agent Running 🚀"}

@app.post("/generate")
# def generate_project(data: UserInput):
#     result = run_pipeline(data.input)
#     return result

def generate_project(data: UserInput):

    user_input = f"""
    Idea: {data.idea}
    Domain: {data.domain}
    Target Users: {data.target_users}
    Budget: {data.budget}
    Platform: {data.platform}
    """

    result = run_pipeline(user_input)
    return result