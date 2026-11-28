import random

def prepare_request(data):
    
    """Prepare payload exactly lke an AI API request."""

    request_payload = {
        "model":"ai-analyst-v1",
        "imput": data,
        "instructions": "Analyze the dta and return summary."
    }
    return request_payload
    
def call_ai_service(payload):
    """ 
    simulates an AI API call
    sometimes succeeds, sometimes fails
    """
    #Simulate network / API Faliure
    if random.choice([True , False]):
        raise ConnectionError("AI Service Unreachable.")

    #Simulated AI Response
    response = {
        "status" : "success",
    "output" : {
         "summary": f"Processed {len(payload['input'])} records.",
         "confidence": "high"
    }
    }
    return response

def handle_ai_response(response):
    """Process AI Output Safely"""
    if response.get("status")!= "success":
        print("AI returned an error.")
        return
    
    output = response.get("output",{})
    print("\n---AI RESULT---")
    print("Summary:", output.get("summary"))
    print("confidence:", output.get("confidence"))

def run_workflow(data):
    """Full AI control"""
    try:
        payload = prepare_request(data)
        response = call_ai_service(payload)
        handle_ai_response(response)

    except ConnectionAbortedError as e:
        print("ERROR:", e)
        print("Retry later or switch AI provider.")

sample_data = [
    {"name":"A", "amount": 500},
    {"name":"B", "amount": 1200},
    {"name":"C", "amount": 300}
]

run_workflow(sample_data)
