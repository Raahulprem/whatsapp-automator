#!/usr/bin/env python3
"""
WhatsApp Automator - Main Script
A simple automation engine for WhatsApp Web

Usage examples:
    python main.py                          # Interactive mode
    python main.py --number "+1234567890" --message "Hello!"  # Direct mode
"""
import argparse
import sys
import time
import os
from whatsapp_automator import WhatsAppAutomator
from colorama import Fore, Style, init

# Initialize colorama for colored output
init(autoreset=True)

def print_banner():
    """Print application banner"""
    banner = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
║                    WhatsApp Web Automator                    ║
║                                                              ║
║  Automate WhatsApp Web to send messages to any number       ║
╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
"""
    print(banner)

def get_user_input():
    """Get phone number and message from user input"""
    print(f"{Fore.YELLOW}Please provide the following information:")
    print()
    
    # Get phone number
    while True:
        phone_number = input(f"{Fore.CYAN}📱 Enter phone number (with country code, e.g., +1234567890): {Style.RESET_ALL}").strip()
        if phone_number:
            break
        print(f"{Fore.RED}❌ Phone number cannot be empty. Please try again.{Style.RESET_ALL}")
    
    # Get message
    while True:
        message = input(f"{Fore.CYAN}💬 Enter message to send: {Style.RESET_ALL}").strip()
        if message:
            break
        print(f"{Fore.RED}❌ Message cannot be empty. Please try again.{Style.RESET_ALL}")
    
    return phone_number, message

def confirm_action(phone_number, message):
    """Ask user to confirm the action"""
    print(f"\n{Fore.YELLOW}📋 Summary:")
    print(f"   📱 Number: {phone_number}")
    print(f"   💬 Message: {message}")
    print()
    
    while True:
        confirm = input(f"{Fore.CYAN}Are you sure you want to send this message? (y/n): {Style.RESET_ALL}").strip().lower()
        if confirm in ['y', 'yes']:
            return True
        elif confirm in ['n', 'no']:
            return False
        print(f"{Fore.RED}Please enter 'y' for yes or 'n' for no.{Style.RESET_ALL}")

def send_message_workflow(phone_number, message, headless=False, use_cache=True, clear_cache=False):
    """
    Execute the complete message sending workflow
    
    Args:
        phone_number (str): Target phone number
        message (str): Message to send
        headless (bool): Run in headless mode
        use_cache (bool): Use profile caching for persistent login
        clear_cache (bool): Clear existing cache before starting
    """
    print(f"\n{Fore.BLUE}🚀 Starting WhatsApp automation...")
    
    try:
        # Handle cache clearing
        if clear_cache:
            import shutil
            import config
            cache_dir = config.DEFAULT_PROFILE_DIR
            if os.path.exists(cache_dir):
                shutil.rmtree(cache_dir)
                print(f"{Fore.BLUE}🗑️  Cleared cached login data")
        
        # Create automator instance
        with WhatsAppAutomator(headless=headless, use_profile_cache=use_cache) as automator:
            print(f"{Fore.BLUE}📱 Opening WhatsApp Web...")
            
            # Open WhatsApp Web and handle login
            automator.open_whatsapp_web()
            
            print(f"\n{Fore.BLUE}📤 Sending message to {phone_number}...")
            
            # Send message to the specified number
            success = automator.send_message_to_number(phone_number, message)
            
            if success:
                print(f"\n{Fore.GREEN}✅ SUCCESS: Message sent successfully!")
                print(f"{Fore.GREEN}   📱 To: {phone_number}")
                print(f"{Fore.GREEN}   💬 Message: {message}")
            else:
                print(f"\n{Fore.RED}❌ FAILED: Could not send message")
                return False
            
            # Keep browser open for a moment to see the result
            print(f"\n{Fore.YELLOW}🕒 Keeping browser open for 3 seconds...")
            time.sleep(3)
            
            return True
            
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}⚠️  Operation cancelled by user")
        return False
    except Exception as e:
        print(f"\n{Fore.RED}❌ ERROR: {str(e)}")
        return False

def main():
    """Main application entry point"""
    parser = argparse.ArgumentParser(
        description="WhatsApp Web Automator - Send messages automatically",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                                    # Interactive mode with cached login
  python main.py -n "+1234567890" -m "Hello!"     # Direct mode
  python main.py --headless -n "+1234567890" -m "Hello!"  # Headless mode
  python main.py --no-cache -n "+1234567890" -m "Hello!"  # No login caching
  python main.py --clear-cache                     # Clear cached login and start fresh
        """
    )
    
    parser.add_argument(
        '-n', '--number',
        help='Phone number with country code (e.g., +1234567890)',
        type=str
    )
    
    parser.add_argument(
        '-m', '--message',
        help='Message to send',
        type=str
    )
    
    parser.add_argument(
        '--headless',
        help='Run in headless mode (browser in background)',
        action='store_true'
    )
    
    parser.add_argument(
        '--no-confirm',
        help='Skip confirmation prompt',
        action='store_true'
    )
    
    parser.add_argument(
        '--no-cache',
        help='Disable profile caching (will require QR scan every time)',
        action='store_true'
    )
    
    parser.add_argument(
        '--clear-cache',
        help='Clear cached login and start fresh',
        action='store_true'
    )
    
    args = parser.parse_args()
    
    # Print banner
    print_banner()
    
    # Determine mode (interactive vs direct)
    if args.number and args.message:
        # Direct mode - use provided arguments
        phone_number = args.number
        message = args.message
        print(f"{Fore.GREEN}🤖 Running in direct mode")
    else:
        # Interactive mode - get input from user
        print(f"{Fore.GREEN}👤 Running in interactive mode")
        phone_number, message = get_user_input()
    
    # Confirm action unless --no-confirm is used
    if not args.no_confirm:
        if not confirm_action(phone_number, message):
            print(f"{Fore.YELLOW}🚫 Operation cancelled by user")
            sys.exit(0)
    
    # Execute the workflow
    success = send_message_workflow(
        phone_number, 
        message, 
        headless=args.headless,
        use_cache=not args.no_cache,
        clear_cache=args.clear_cache
    )
    
    if success:
        print(f"\n{Fore.GREEN}🎉 All done! Message sent successfully.")
        sys.exit(0)
    else:
        print(f"\n{Fore.RED}💥 Something went wrong. Please try again.")
        sys.exit(1)

if __name__ == "__main__":
    main()