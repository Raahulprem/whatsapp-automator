#!/usr/bin/env python3
"""
WhatsApp API Client
Example client for interacting with the WhatsApp Automation API
"""
import requests
import json
import time
from typing import Dict, Any, Optional

class WhatsAppAPIClient:
    """Client for WhatsApp Automation API"""
    
    def __init__(self, base_url: str = "http://localhost:8000", api_key: str = "your-secret-api-key-here"):
        """
        Initialize API client
        
        Args:
            base_url: API server base URL
            api_key: API authentication key
        """
        self.base_url = base_url.rstrip('/')
        self.api_key = api_key
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
    
    def _make_request(self, method: str, endpoint: str, data: Optional[Dict] = None) -> Dict[str, Any]:
        """Make HTTP request to API"""
        url = f"{self.base_url}{endpoint}"
        
        try:
            if method.upper() == "GET":
                response = requests.get(url, headers=self.headers)
            elif method.upper() == "POST":
                response = requests.post(url, headers=self.headers, json=data)
            elif method.upper() == "DELETE":
                response = requests.delete(url, headers=self.headers)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")
            
            response.raise_for_status()
            return response.json()
            
        except requests.exceptions.RequestException as e:
            return {"error": str(e), "success": False}
    
    def get_status(self) -> Dict[str, Any]:
        """Get automation status"""
        return self._make_request("GET", "/status")
    
    def send_message(self, phone_number: str, message: str, priority: str = "normal") -> Dict[str, Any]:
        """
        Send message (async - returns immediately with message ID)
        
        Args:
            phone_number: Phone number with country code
            message: Message to send
            priority: Message priority (low, normal, high)
        """
        data = {
            "phone_number": phone_number,
            "message": message,
            "priority": priority
        }
        return self._make_request("POST", "/send", data)
    
    def send_message_immediate(self, phone_number: str, message: str) -> Dict[str, Any]:
        """
        Send message immediately (sync - waits for completion)
        
        Args:
            phone_number: Phone number with country code
            message: Message to send
        """
        data = {
            "phone_number": phone_number,
            "message": message
        }
        return self._make_request("POST", "/send-immediate", data)
    
    def get_message_status(self, message_id: str) -> Dict[str, Any]:
        """Get status of specific message"""
        return self._make_request("GET", f"/message/{message_id}")
    
    def get_queue(self) -> Dict[str, Any]:
        """Get all messages in queue"""
        return self._make_request("GET", "/queue")
    
    def cancel_message(self, message_id: str) -> Dict[str, Any]:
        """Cancel a queued message"""
        return self._make_request("DELETE", f"/queue/{message_id}")
    
    def reset_session(self) -> Dict[str, Any]:
        """Reset WhatsApp session (force re-login)"""
        return self._make_request("POST", "/reset-session")
    
    def wait_for_message(self, message_id: str, timeout: int = 60) -> Dict[str, Any]:
        """
        Wait for message to complete
        
        Args:
            message_id: Message ID to wait for
            timeout: Timeout in seconds
        """
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            status = self.get_message_status(message_id)
            
            if "error" in status:
                return status
            
            if status.get("status") in ["completed", "failed", "cancelled"]:
                return status
            
            time.sleep(1)
        
        return {"error": "Timeout waiting for message completion", "success": False}

def main():
    """Example usage of the API client"""
    # Initialize client
    client = WhatsAppAPIClient()
    
    print("🤖 WhatsApp API Client Example")
    print("=" * 40)
    
    # Check status
    print("\n1. Checking API status...")
    status = client.get_status()
    print(f"Status: {json.dumps(status, indent=2, default=str)}")
    
    if not status.get("logged_in"):
        print("❌ WhatsApp not logged in. Please check the server.")
        return
    
    # Get user input
    phone_number = input("\nEnter phone number (with country code): ").strip()
    message = input("Enter message: ").strip()
    
    if not phone_number or not message:
        print("❌ Phone number and message are required")
        return
    
    print(f"\n2. Sending message...")
    print(f"   📱 To: {phone_number}")
    print(f"   💬 Message: {message}")
    
    # Option 1: Async send (recommended for production)
    result = client.send_message(phone_number, message)
    print(f"Send result: {json.dumps(result, indent=2, default=str)}")
    
    if result.get("success"):
        message_id = result.get("message_id")
        print(f"\n3. Waiting for completion...")
        
        # Wait for completion
        final_status = client.wait_for_message(message_id, timeout=30)
        print(f"Final status: {json.dumps(final_status, indent=2, default=str)}")
        
        if final_status.get("status") == "completed":
            print("✅ Message sent successfully!")
        else:
            print(f"❌ Message failed: {final_status.get('error', 'Unknown error')}")
    
    # Show queue
    print(f"\n4. Current queue:")
    queue = client.get_queue()
    if isinstance(queue, list):
        for item in queue[-5:]:  # Show last 5 items
            print(f"   {item.get('message_id', 'N/A')[:8]}... - {item.get('status', 'N/A')} - {item.get('phone_number', 'N/A')}")
    else:
        print(f"   Error getting queue: {queue}")

if __name__ == "__main__":
    main()