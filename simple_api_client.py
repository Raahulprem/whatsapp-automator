#!/usr/bin/env python3
"""
Simple API Client for WhatsApp
Direct API calls without Chrome conflicts
"""
import requests
import json
import sys
import time
from colorama import Fore, init

# Initialize colorama
init(autoreset=True)

def send_message(phone_number, message):
    """Send message via API"""
    
    # Ensure phone number format
    if not phone_number.startswith('+'):
        phone_number = '+' + phone_number
    
    print(f"{Fore.CYAN}🤖 WhatsApp API Client")
    print(f"{Fore.BLUE}📱 To: {phone_number}")
    print(f"{Fore.BLUE}💬 Message: {message}")
    print("-" * 50)
    
    # API configuration
    url = "http://localhost:8000/send-immediate"
    headers = {
        "Authorization": "Bearer demo-api-key-change-this",
        "Content-Type": "application/json"
    }
    data = {
        "phone_number": phone_number,
        "message": message
    }
    
    try:
        print(f"{Fore.BLUE}🔗 Connecting to API server...")
        
        # Check if server is running
        health_response = requests.get("http://localhost:8000/health", timeout=3)
        if health_response.status_code != 200:
            print(f"{Fore.RED}❌ API server not responding")
            return False
        
        print(f"{Fore.GREEN}✅ API server connected")
        print(f"{Fore.BLUE}📤 Sending message...")
        
        # Send message
        response = requests.post(url, headers=headers, json=data, timeout=30)
        
        print(f"{Fore.CYAN}📊 Response Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"{Fore.CYAN}📄 Response: {json.dumps(result, indent=2)}")
            
            if result.get("success"):
                print(f"\n{Fore.GREEN}🎉 SUCCESS!")
                print(f"{Fore.GREEN}✅ Message sent to {phone_number}")
                print(f"{Fore.GREEN}📝 Message ID: {result.get('message_id', 'N/A')}")
                return True
            else:
                print(f"\n{Fore.RED}❌ FAILED!")
                print(f"{Fore.RED}Error: {result.get('error', 'Unknown error')}")
                return False
        else:
            print(f"\n{Fore.RED}❌ HTTP ERROR!")
            print(f"{Fore.RED}Status: {response.status_code}")
            print(f"{Fore.RED}Response: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"\n{Fore.RED}❌ CONNECTION ERROR!")
        print(f"{Fore.YELLOW}💡 Is the API server running?")
        print(f"{Fore.CYAN}   Start with: python start_api.py")
        return False
        
    except requests.exceptions.Timeout:
        print(f"\n{Fore.YELLOW}⏱️  TIMEOUT!")
        print(f"{Fore.YELLOW}The request timed out, but message might still be processing...")
        return False
        
    except Exception as e:
        print(f"\n{Fore.RED}❌ UNEXPECTED ERROR!")
        print(f"{Fore.RED}Error: {str(e)}")
        return False

def main():
    """Main function"""
    if len(sys.argv) != 3:
        print(f"{Fore.CYAN}Usage: python simple_api_client.py <phone> <message>")
        print(f"{Fore.CYAN}Example: python simple_api_client.py 8778831896 'Hello World!'")
        sys.exit(1)
    
    phone_number = sys.argv[1]
    message = sys.argv[2]
    
    success = send_message(phone_number, message)
    
    if success:
        print(f"\n{Fore.GREEN}✨ All done!")
    else:
        print(f"\n{Fore.RED}💥 Message failed to send")
        sys.exit(1)

if __name__ == "__main__":
    main()