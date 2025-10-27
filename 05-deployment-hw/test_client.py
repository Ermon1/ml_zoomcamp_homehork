import requests
import json

def test_api():
    url = "http://localhost:8000/predict"
    client = {
        "lead_source": "organic_search",
        "number_of_courses_viewed": 4,
        "annual_income": 80304.0
    }
    
    print("Testing API...")
    print(f"URL: {url}")
    print(f"Client data: {client}")
    
    try:
        response = requests.post(url, json=client)
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"Response: {result}")
            probability = result.get('probability', 'Not found')
            print(f"Probability of conversion: {probability:.3f}" if isinstance(probability, (int, float)) else f"Probability: {probability}")
            return result
        else:
            print(f"Error: {response.text}")
            return None
            
    except requests.exceptions.ConnectionError:
        print("Error: Cannot connect to the server. Make sure the FastAPI server is running on port 8000.")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None

if __name__ == "__main__":
    test_api()