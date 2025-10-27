import requests
import json

def test_api():
    url = "http://localhost:8001/predict"
    client = {
        "lead_source": "organic_search",
        "number_of_courses_viewed": 4,
        "annual_income": 80304.0
    }
    
    print("Testing Docker API...")
    print(f"URL: {url}")
    print(f"Client data: {client}")
    
    try:
        response = requests.post(url, json=client)
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"Response: {result}")
            probability = result.get('probability', 'Not found')
            if isinstance(probability, (int, float)):
                print(f"Probability of conversion: {probability:.3f}")
            else:
                print(f"Probability: {probability}")
            return result
        else:
            print(f"Error: {response.text}")
            return None
            
    except requests.exceptions.ConnectionError:
        print("Error: Cannot connect to the Docker server. Make sure the container is running on port 8001.")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None

if __name__ == "__main__":
    test_api()
