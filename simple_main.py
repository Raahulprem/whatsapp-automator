#!/usr/bin/env python3
"""
Simple WhatsApp Automator - No profile caching to avoid conflicts
"""
import argparse
import sys
import time
from whatsapp_automator import WhatsAppAutomator
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

def print_banner():
    """Print simple banner"""
    print(f"\n{Fore.CYAN}🤖 WhatsApp Automator (Simple Mode){Style.RESET_ALL}")
    print("=" * 50)

def main():
    """Simple main function"""
    parser = argparse.ArgumentParser(description="Simple WhatsApp Automator")
    parser.add_argument('-n', '--number', required=True, help='Phone number with country code')
    parser.add_argument('-m', '--message', required=True, help='Message to send')
    
    args = parser.parse_args()
    
    print_banner()
    print(f"{Fore.BLUE}📱 Number: {args.number}")
    print(f"{Fore.BLUE}💬 Message: {args.message}")
    print()
    
    try:
        # Create automator with consistent session to preserve login
        automator = WhatsAppAutomator(use_profile_cache=True, session_name="simple_persistent")
        
        print(f"{Fore.BLUE}Setting up browser...")
        automator.setup_driver()
        
        print(f"{Fore.BLUE}Opening WhatsApp Web...")
        automator.open_whatsapp_web()
        
        print(f"{Fore.BLUE}Sending message...")
        success = automator.send_message_to_number(args.number, args.message)
        
        if success:
            print(f"{Fore.GREEN}✅ Message sent successfully!")
        else:
            print(f"{Fore.RED}❌ Failed to send message")
            
        print(f"{Fore.BLUE}Waiting 5 seconds...")
        time.sleep(5)
        
        automator.close()
        
    except Exception as e:
        print(f"{Fore.RED}❌ Error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()