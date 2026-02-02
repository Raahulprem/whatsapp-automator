#!/usr/bin/env python3
"""
Test WhatsApp Automator independently
"""
import time
from whatsapp_automator import WhatsAppAutomator
from colorama import Fore, init

# Initialize colorama
init(autoreset=True)

def test_automator():
    """Test the automator independently"""
    print(f"{Fore.CYAN}🧪 Testing WhatsApp Automator")
    print("=" * 50)
    
    try:
        print(f"{Fore.BLUE}🔧 Creating automator instance...")
        automator = WhatsAppAutomator(use_profile_cache=True)
        
        print(f"{Fore.BLUE}🌐 Setting up driver...")
        automator.setup_driver()
        
        print(f"{Fore.BLUE}📱 Opening WhatsApp Web...")
        automator.open_whatsapp_web()
        
        print(f"{Fore.BLUE}🔍 Checking login status...")
        if automator.is_logged_in:
            print(f"{Fore.GREEN}✅ Successfully logged in!")
            
            # Test opening a chat
            test_number = "+917025650382"
            print(f"{Fore.BLUE}💬 Testing chat opening for {test_number}...")
            
            if automator.open_chat_by_number(test_number):
                print(f"{Fore.GREEN}✅ Chat opened successfully!")
                
                # Test sending a message
                test_message = "Test message from independent test"
                print(f"{Fore.BLUE}📤 Testing message sending...")
                
                if automator.send_message(test_message):
                    print(f"{Fore.GREEN}✅ Message sent successfully!")
                else:
                    print(f"{Fore.RED}❌ Failed to send message")
            else:
                print(f"{Fore.RED}❌ Failed to open chat")
        else:
            print(f"{Fore.YELLOW}⚠️  Not logged in - QR code scan needed")
        
        print(f"{Fore.BLUE}🧹 Cleaning up...")
        automator.close()
        
        print(f"{Fore.GREEN}🎉 Test completed!")
        
    except Exception as e:
        print(f"{Fore.RED}❌ Test failed: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_automator() 