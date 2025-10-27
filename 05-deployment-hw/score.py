import pickle

def load_model():
    with open('pipeline_v1.bin', 'rb') as f:
        pipeline = pickle.load(f)
    return pipeline

def score_client():
    pipeline = load_model()
    
    client = {
        "lead_source": "paid_ads",
        "number_of_courses_viewed": 2,
        "annual_income": 79276.0
    }
    
    probabilities = pipeline.predict_proba([client])[0]
    probability_convert = probabilities[1]
    
    print(f"Probability of conversion: {probability_convert:.3f}")
    return probability_convert

if __name__ == "__main__":
    score_client()