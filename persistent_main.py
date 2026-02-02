#!/usr/bin/env python3
"""
WhatsApp Automator - Persistent Login Version
This version prioritizes maintaining your login session so you don't need to scan QR code repeatedly
"""
import argparse
import sys
import time
import os
from whatsapp_automator import WhatsAppAutomator
from colorama import Fore, Style, init
import config

# Initialize colorama
init(autoreset=True)

def print_banner():
    """Print banner"""
    banner = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
║               WhatsApp Persistent Automator                  ║
║                                                              ║
║            🔐 Login Once, Use Forever! 🔐                    ║
╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
"""
    print(banner)

def check_existing_session():
    """Check if there's an existing cached session"""
    cache_dir = config.DEFAULT_PROFILE_DIR
    if os.path.exists(cache_dir):
        # Check for WhatsApp-specific cache files
        whatsapp_indicators = [
            "Default/Preferences",
            "Default/Local Storage",
            "Default/Session Storage"
        ]
        
        has_cache = any(os.path.exists(os.path.join(cache_dir, indicator)) 
                       for indicator in whatsapp_indicators)
        
        if has_cache:
            print(f"{Fore.GREEN}✅ Found existing login session!")
            print(f"{Fore.CYAN}📱 You should NOT need to scan QR code")
            return True
    
    print(f"{Fore.YELLOW}⚠️  No cached session found")
    print(f"{Fore.CYAN}📱 You will need to scan QR code ONCE")
    return False

def main():
    """Main function with persistent session focus"""
    parser = argparse.ArgumentParser(
        description="WhatsApp Automator with Persistent Login"
    )
    
    parser.add_argument('-n', '--number', help='Phone number with country code')
    parser.add_argument('-m', '--message', help='Message to send')
    parser.add_argument('--reset', help='Reset cached login', action='store_true')
    
    args = parser.parse_args()
    
    print_banner()
    
    # Handle reset option
    if args.reset:
        import shutil
        cache_dir = config.DEFAULT_PROFILE_DIR
        if os.path.exists(cache_dir):
            shutil.rmtree(cache_dir)
            print(f"{Fore.BLUE}🗑️  Cleared cached login")
        print(f"{Fore.YELLOW}Next run will require QR scan")
        return
    
    # Check existing session
    has_session = check_existing_session()
    
    # Get phone number and message
    if args.number and args.message:
        phone_number = args.number
        message = args.message
    else:
        print(f"\n{Fore.BLUE}📝 Enter message details:")
        phone_number = input(f"{Fore.CYAN}Phone number (with country code): {Style.RESET_ALL}").strip()
        message = input(f"{Fore.CYAN}Message: {Style.RESET_ALL}").strip()
    
    if not phone_number or not message:
        print(f"{Fore.RED}❌ Phone number and message are required")
        sys.exit(1)
    
    print(f"\n{Fore.BLUE}🚀 Starting automation...")
    print(f"{Fore.BLUE}📱 To: {phone_number}")
    print(f"{Fore.BLUE}💬 Message: {message}")
    
    try:
        # Create automator with consistent session to preserve login
        session_name = "standalone_persistent"
        with WhatsAppAutomator(use_profile_cache=True, session_name=session_name) as automator:
            
            if not has_session:
                print(f"\n{Fore.YELLOW}🔐 FIRST TIME SETUP:")
                print(f"{Fore.YELLOW}   1. WhatsApp Web will open")
                print(f"{Fore.YELLOW}   2. Scan QR code with your phone")
                print(f"{Fore.YELLOW}   3. This login will be saved!")
                print(f"{Fore.YELLOW}   4. Future runs won't need QR scan")
                input(f"\n{Fore.CYAN}Press Enter to continue...")
            
            # Open WhatsApp Web
            automator.open_whatsapp_web()
            
            # Send message
            success = automator.send_message_to_number(phone_number, message)
            
            if success:
                print(f"\n{Fore.GREEN}🎉 SUCCESS!")
                print(f"{Fore.GREEN}✅ Message sent to {phone_number}")
                print(f"{Fore.CYAN}💾 Login session saved for future use")
            else:
                print(f"\n{Fore.RED}❌ Failed to send message")
                return False
            
            # Keep browser open briefly
            print(f"\n{Fore.BLUE}⏳ Keeping open for 3 seconds...")
            time.sleep(3)
            
            return True
            
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}⚠️  Cancelled by user")
        return False
    except Exception as e:
        print(f"\n{Fore.RED}❌ Error: {str(e)}")
        return False

if __name__ == "__main__":
    success = main()
    if success:
        print(f"\n{Fore.GREEN}🎯 Next time, just run:")
        print(f"{Fore.CYAN}   python persistent_main.py -n \"+917025650382\" -m \"Your message\"")
        print(f"{Fore.CYAN}   No QR scan needed! 🚀")
    else:
        print(f"\n{Fore.RED}💥 Something went wrong")
        sys.exit(1)