from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from typing import Dict

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development only; restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SCENARIO_DATA: Dict[str, Dict[str, list]] = {
    "scenario 1": {
        "EU":     [242, 240, 238, 130, 128, 122, 120, 121, 224, 229, 235, 239],
        "non-EU": [139, 137, 135, 127, 80, 70, 60, 65, 122, 126, 132, 136],
    },
    "scenario 2": {
        "EU":     [200, 210, 220, 230, 240, 250, 260, 270, 280, 290, 300, 310],
        "non-EU": [100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200, 210],
    },
    "scenario 3": {
        "EU":     [150, 160, 170, 180, 190, 200, 210, 220, 230, 240, 250, 260],
        "non-EU": [90, 95, 100, 105, 110, 115, 120, 125, 130, 135, 140, 145],
    }
}

@app.get("/data/{scenario}")
def get_data(scenario: str):
    scenario = scenario.lower()
    if scenario in SCENARIO_DATA:
        return SCENARIO_DATA[scenario]
    return {"error": "Scenario not found"}

# commands to use in the terminal: 
# # pip install fastapi uvicorn
# # pip install fastapi[all] # to install all dependencies including uvicorn, requests, etc.
# uvicorn oracle_api:app --reload --port 5001 #to run in windows using uvircorn
# gunicorn -k uvicorn.workers.UvicornWorker oracle_api:app --bind 0.0.0.0:5001    # to run in linux using gunicorn