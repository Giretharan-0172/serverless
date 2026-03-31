import json
def handle(event, context):
    """
    Receives an HTTP request from the OpenFaaS Gateway
    and processes it for the InfoByte platform.
    """
    try:
        # Extract the payload from the event body
        req = event.body.decode('utf-8') if isinstance(event.body, bytes) else str(event.body)
        
        try:
            data = json.loads(req)
            headline = data.get("headline", req)
        except json.JSONDecodeError:
            headline = req

        # Mock Categorization Logic
        category = "Technology" if "AI" in headline or "Cloud" in headline else "General News"
        
        response_payload = {
            "status": "success",
            "platform": "InfoByte-Serverless-Engine",
            "processed_headline": headline.strip(),
            "assigned_category": category
        }
        
        # The new template automatically serializes Python dictionaries to JSON!
        return {
            "statusCode": 200,
            "body": response_payload,
            "headers": {
                "Content-Type": "application/json"
            }
        }
        
    except Exception as e:
        return {
            "statusCode": 500,
            "body": {"error": str(e)}
        }
