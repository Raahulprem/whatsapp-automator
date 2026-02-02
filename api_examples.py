#!/usr/bin/env python3
"""
WhatsApp API Usage Examples
Demonstrates various ways to use the WhatsApp Automation API
"""
import requests
import json
import time
from api_client import WhatsAppAPIClient

# API Configuration
API_BASE_URL = "http://localhost:8000"
API_KEY = "your-secret-api-key-here"

def example_1_simple_send():
    """Example 1: Simple message sending"""
    print("🔥 Example 1: Simple Message Send")
    print("-" * 40)
    
    client = WhatsAppAPIClient(API_BASE_URL, API_KEY)
    
    # Send message immediately (synchronous)
    result = client.send_message_immediate(
        phone_number="+1234567890",
        message="Hello from WhatsApp API! 🤖"
    )
    
    print(f"Result: {json.dumps(result, indent=2, default=str)}")
    
    if result.get("success"):
        print("✅ Message sent successfully!")
    else:
        print(f"❌ Failed: {result.get('error')}")

def example_2_async_send():
    """Example 2: Async message sending with status tracking"""
    print("\n🚀 Example 2: Async Message Send")
    print("-" * 40)
    
    client = WhatsAppAPIClient(API_BASE_URL, API_KEY)
    
    # Send message asynchronously
    result = client.send_message(
        phone_number="+1234567890",
        message="This is an async message! 📱",
        priority="high"
    )
    
    print(f"Send result: {json.dumps(result, indent=2, default=str)}")
    
    if result.get("success"):
        message_id = result.get("message_id")
        print(f"Message queued with ID: {message_id}")
        
        # Track status
        print("Tracking status...")
        final_status = client.wait_for_message(message_id, timeout=30)
        print(f"Final status: {json.dumps(final_status, indent=2, default=str)}")

def example_3_bulk_messages():
    """Example 3: Sending multiple messages"""
    print("\n📢 Example 3: Bulk Messages")
    print("-" * 40)
    
    client = WhatsAppAPIClient(API_BASE_URL, API_KEY)
    
    # List of messages to send
    messages = [
        {
            "phone_number": "+1234567890",
            "message": "Message 1: Welcome! 👋",
            "priority": "high"
        },
        {
            "phone_number": "+0987654321", 
            "message": "Message 2: Update notification 📬",
            "priority": "normal"
        },
        {
            "phone_number": "+1122334455",
            "message": "Message 3: Reminder ⏰",
            "priority": "low"
        }
    ]
    
    message_ids = []
    
    # Send all messages
    for msg in messages:
        result = client.send_message(**msg)
        if result.get("success"):
            message_ids.append(result.get("message_id"))
            print(f"✅ Queued: {msg['phone_number']} - {result.get('message_id')[:8]}...")
        else:
            print(f"❌ Failed: {msg['phone_number']} - {result.get('error')}")
    
    # Wait for all to complete
    print(f"\nWaiting for {len(message_ids)} messages to complete...")
    for msg_id in message_ids:
        status = client.wait_for_message(msg_id, timeout=20)
        print(f"  {msg_id[:8]}... - {status.get('status', 'unknown')}")

def example_4_curl_commands():
    """Example 4: Show equivalent cURL commands"""
    print("\n🌐 Example 4: cURL Commands")
    print("-" * 40)
    
    base_url = API_BASE_URL
    api_key = API_KEY
    
    curl_commands = [
        {
            "description": "Check API Status",
            "command": f"""curl -X GET "{base_url}/status" \\
  -H "Authorization: Bearer {api_key}" \\
  -H "Content-Type: application/json" """
        },
        {
            "description": "Send Message Immediately", 
            "command": f"""curl -X POST "{base_url}/send-immediate" \\
  -H "Authorization: Bearer {api_key}" \\
  -H "Content-Type: application/json" \\
  -d '{{
    "phone_number": "+1234567890",
    "message": "Hello from cURL! 🤖"
  }}'"""
        },
        {
            "description": "Send Message Async",
            "command": f"""curl -X POST "{base_url}/send" \\
  -H "Authorization: Bearer {api_key}" \\
  -H "Content-Type: application/json" \\
  -d '{{
    "phone_number": "+1234567890", 
    "message": "Async message from cURL! 📱",
    "priority": "high"
  }}'"""
        },
        {
            "description": "Get Queue Status",
            "command": f"""curl -X GET "{base_url}/queue" \\
  -H "Authorization: Bearer {api_key}" \\
  -H "Content-Type: application/json" """
        }
    ]
    
    for cmd in curl_commands:
        print(f"\n{cmd['description']}:")
        print(cmd['command'])

def example_5_javascript_fetch():
    """Example 5: JavaScript fetch examples"""
    print("\n🟨 Example 5: JavaScript Examples")
    print("-" * 40)
    
    js_examples = [
        {
            "description": "Send Message (JavaScript)",
            "code": f"""
// Send message using fetch
const sendMessage = async (phoneNumber, message) => {{
  const response = await fetch('{API_BASE_URL}/send-immediate', {{
    method: 'POST',
    headers: {{
      'Authorization': 'Bearer {API_KEY}',
      'Content-Type': 'application/json'
    }},
    body: JSON.stringify({{
      phone_number: phoneNumber,
      message: message
    }})
  }});
  
  const result = await response.json();
  console.log('Result:', result);
  return result;
}};

// Usage
sendMessage('+1234567890', 'Hello from JavaScript! 🚀');
"""
        },
        {
            "description": "Check Status (JavaScript)",
            "code": f"""
// Check API status
const checkStatus = async () => {{
  const response = await fetch('{API_BASE_URL}/status', {{
    headers: {{
      'Authorization': 'Bearer {API_KEY}'
    }}
  }});
  
  const status = await response.json();
  console.log('Status:', status);
  return status;
}};

checkStatus();
"""
        }
    ]
    
    for example in js_examples:
        print(f"\n{example['description']}:")
        print(example['code'])

def example_6_python_requests():
    """Example 6: Raw Python requests examples"""
    print("\n🐍 Example 6: Raw Python Requests")
    print("-" * 40)
    
    python_code = f"""
import requests

# Configuration
API_BASE_URL = "{API_BASE_URL}"
API_KEY = "{API_KEY}"
HEADERS = {{
    "Authorization": f"Bearer {{API_KEY}}",
    "Content-Type": "application/json"
}}

# Send message
def send_message(phone_number, message):
    data = {{
        "phone_number": phone_number,
        "message": message
    }}
    
    response = requests.post(
        f"{{API_BASE_URL}}/send-immediate",
        json=data,
        headers=HEADERS
    )
    
    return response.json()

# Check status
def get_status():
    response = requests.get(
        f"{{API_BASE_URL}}/status",
        headers=HEADERS
    )
    
    return response.json()

# Usage examples
status = get_status()
print("Status:", status)

result = send_message("+1234567890", "Hello from Python! 🐍")
print("Result:", result)
"""
    
    print(python_code)

def main():
    """Run all examples"""
    print("🤖 WhatsApp API Examples")
    print("=" * 50)
    
    print("Note: Update phone numbers and API key before running!")
    print("These examples demonstrate the API usage patterns.\n")
    
    # Show examples (commented out actual calls to avoid sending real messages)
    example_4_curl_commands()
    example_5_javascript_fetch()
    example_6_python_requests()
    
    print(f"\n📚 More examples:")
    print(f"  - Start API server: python api_server.py")
    print(f"  - Test client: python api_client.py")
    print(f"  - API docs: http://localhost:8000/docs")
    
    # Uncomment these to run actual API calls:
    # example_1_simple_send()
    # example_2_async_send()  
    # example_3_bulk_messages()

if __name__ == "__main__":
    main()