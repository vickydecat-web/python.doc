def call_ai_analysis(data):
    """Simulated AI response based on data size"""
    if len(data) >= 5:
        confidence = "high"
    elif len(data) >= 3:
        confidence = "medium"
    else:
        confidence = "low"
    
    return{
        "status": "success",
        "confidence" : confidence,
        "summary": f"Analyzed {len(data)} records"
    }

def route_based_on_ai(ai_result):
    """Decision engine (THIS IS THE AGENT CORE)"""
    confidence = ai_result.get("confidence")

    if confidence == "high":
        send_to_sales(ai_result)
    
    elif confidence == "medium":
        request_more_data(ai_result)

    elif confidence == "low":
        discard_lead(ai_result)

    else:
        log_unknown_case(ai_result)

    
def send_to_sales(result):
    print("ACTION - Send to SALES TEAM")
    print("Reason:", result["summary"])

def request_more_data(result):
    print("ACTION - Request MORE DATA from client")
    print("Reason:", result["summary"])

def discard_lead(result):
    print("ACTION - lead DISCARDED")
    print("Reason:", result["summary"])

def log_unknown_case(result):
    print("ACTION - Logged for manual review")
    print("Reason:", result)

def run_agent(data):
    ai_result = call_ai_analysis(data)
    route_based_on_ai(ai_result)

#  ---Example Execution---

leads_data = [
    {"name": "client A"},
    {"name": "client B"},
    {"name": "client C"},
    {"name": "client D"}
]

run_agent(leads_data)
