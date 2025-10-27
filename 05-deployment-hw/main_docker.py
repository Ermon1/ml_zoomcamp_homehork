from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import os

app = FastAPI()

# Load the model directly from /code
try:
    print("=== DEBUG INFO ===")
    print("Current directory:", os.getcwd())
    print("Files in current directory:", os.listdir('.'))
    print("Checking /code directory...")
    if os.path.exists('/code'):
        print("Files in /code:", os.listdir('/code'))
    else:
        print("/code directory does not exist")
    
    print("Attempting to load model from /code/pipeline_v2.bin")
    with open('/code/pipeline_v2.bin', 'rb') as f:
        pipeline = pickle.load(f)
    print("=== MODEL LOADED SUCCESSFULLY! ===")
    
except Exception as e:
    print(f"=== ERROR LOADING MODEL: {e} ===")
    pipeline = None

class Client(BaseModel):
    lead_source: str
    number_of_courses_viewed: int
    annual_income: float

@app.post("/predict")
def predict(client: Client):
    if pipeline is None:
        return {"error": "Model not loaded", "probability": 0.5}
    
    client_dict = client.dict()
    probabilities = pipeline.predict_proba([client_dict])[0]
    probability_convert = float(probabilities[1])
    
    return {"probability": probability_convert}

@app.get("/")
def home():
    return {"message": "Lead Scoring API is running!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
