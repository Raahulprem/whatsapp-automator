#!/usr/bin/env python3
"""
Quick Send - Simple WhatsApp message sender
Uses the API approach to avoid Chrome conflicts
"""
import requests
import json
import sys
from colorama import Fore, init

# Initialize colorama
init(autoreset=True)

def print_banner():
    """Print banner"""
    banner = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
║                     Quick WhatsApp Send                      ║
║                                                              ║
║                  🚀 Fast & Reliable 🚀                       ║
╚══════════════════════════════════════════════════════════════╝{Fore.RESET}
"""
    print(banner)

def check_api_status():
    """Check if API server is running"""
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            print(f"{Fore.GREEN}✅ API server is running")
            return True
    except:
        pass
    
    print(f"{Fore.RED}❌ API server not running")
    print(f"{Fore.YELLOW}💡 Start it with: python start_api.py")
    return False

def send_via_api(phone_number, message):
    """Send message via API"""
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
        print(f"{Fore.BLUE}📤 Sending message via API...")
        response = requests.post(url, headers=headers, json=data, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            if result.get("success"):
                print(f"{Fore.GREEN}✅ Message sent successfully!")
                print(f"{Fore.CYAN}📱 To: {phone_number}")
                print(f"{Fore.CYAN}💬 Message: {message}")
                return True
            else:
                print(f"{Fore.RED}❌ API returned error: {result.get('error', 'Unknown error')}")
                return False
        else:
            print(f"{Fore.RED}❌ HTTP Error {response.status_code}: {response.text}")
            return False
            
    except requests.exceptions.Timeout:
        print(f"{Fore.RED}❌ Request timeout - message may still be processing")
        return False
    except Exception as e:
        print(f"{Fore.RED}❌ Error: {str(e)}")
        return False

def send_via_direct(phone_number, message):
    """Send message directly (fallback)"""
    print(f"{Fore.BLUE}📱 Using direct method (new Chrome instance)...")
    
    try:
        # Import here to avoid conflicts if API method works
        from whatsapp_automator import WhatsAppAutomator
        import uuid
        
        # Use completely unique profile to avoid any conflicts
        unique_session = f"quick_{uuid.uuid4().hex[:8]}"
        
        with WhatsAppAutomator(use_profile_cache=True, session_name=unique_session) as automator:
            automator.open_whatsapp_web()
            success = automator.send_message_to_number(phone_number, message)
            
            if success:
                print(f"{Fore.GREEN}✅ Message sent successfully!")
                return True
            else:
                print(f"{Fore.RED}❌ Failed to send message")
                return False
                
    except Exception as e:
        print(f"{Fore.RED}❌ Direct method failed: {str(e)}")
        return False

def main():
    """Main function"""
    print_banner()
    
    # Get arguments or prompt
    if len(sys.argv) >= 3:
        phone_number = sys.argv[1]
        message = " ".join(sys.argv[2:])
    else:
        print(f"{Fore.BLUE}📝 Enter message details:")
        phone_number = input(f"{Fore.CYAN}Phone number (with +country code): {Fore.RESET}").strip()
        message = input(f"{Fore.CYAN}Message: {Fore.RESET}").strip()
    
    if not phone_number or not message:
        print(f"{Fore.RED}❌ Phone number and message are required")
        print(f"\n{Fore.CYAN}Usage: python quick_send.py '+1234567890' 'Your message'")
        sys.exit(1)
    
    # Ensure phone number has + prefix
    if not phone_number.startswith('+'):
        phone_number = '+' + phone_number
    
    print(f"\n{Fore.BLUE}🚀 Attempting to send message...")
    print(f"{Fore.BLUE}📱 To: {phone_number}")
    print(f"{Fore.BLUE}💬 Message: {message}")
    print()
    
    # Method 1: Try API first (faster, no Chrome conflicts)
    if check_api_status():
        print(f"{Fore.BLUE}🔄 Method 1: Using API server...")
        if send_via_api(phone_number, message):
            print(f"\n{Fore.GREEN}🎉 Success via API!")
            return
        else:
            print(f"{Fore.YELLOW}⚠️  API method failed, trying direct method...")
    else:
        print(f"{Fore.YELLOW}⚠️  API not available, using direct method...")
    
    # Method 2: Direct Chrome instance (fallback)
    print(f"\n{Fore.BLUE}🔄 Method 2: Direct Chrome instance...")
    if send_via_direct(phone_number, message):
        print(f"\n{Fore.GREEN}🎉 Success via direct method!")
    else:
        print(f"\n{Fore.RED}💥 Both methods failed")
        print(f"\n{Fore.YELLOW}💡 Troubleshooting:")
        print(f"   1. Make sure WhatsApp Web works in your browser")
        print(f"   2. Try starting the API server: python start_api.py")
        print(f"   3. Check your phone number format: +countrycode123456789")
        sys.exit(1)

if __name__ == "__main__":
    main()