#!/usr/bin/env python3
"""
Terminal WhatsApp Sender
Works independently of API server - no profile conflicts
"""
import argparse
import sys
import time
import os
import tempfile
import uuid
from whatsapp_automator import WhatsAppAutomator
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

def print_banner():
    """Print banner"""
    banner = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
║                  Terminal WhatsApp Sender                    ║
║                                                              ║
║              🖥️  Independent Terminal Mode 🖥️               ║
╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
"""
    print(banner)

def create_isolated_profile():
    """Create a completely isolated Chrome profile"""
    # Use temporary directory with unique name
    temp_dir = tempfile.gettempdir()
    profile_name = f"whatsapp_terminal_{uuid.uuid4().hex[:8]}"
    profile_path = os.path.join(temp_dir, profile_name)
    
    # Ensure directory exists
    os.makedirs(profile_path, exist_ok=True)
    
    return profile_path

def send_message_terminal(phone_number, message, use_temp_profile=True):
    """Send message using terminal method"""
    
    print(f"{Fore.BLUE}🚀 Starting terminal WhatsApp sender...")
    print(f"{Fore.BLUE}📱 To: {phone_number}")
    print(f"{Fore.BLUE}💬 Message: {message}")
    print()
    
    try:
        if use_temp_profile:
            # Use completely isolated temporary profile
            profile_path = create_isolated_profile()
            print(f"{Fore.YELLOW}🔒 Using isolated profile: {profile_path}")
            print(f"{Fore.YELLOW}📱 You will need to scan QR code (login not saved)")
            
            automator = WhatsAppAutomator(
                use_profile_cache=False,  # Don't use persistent cache
                profile_path=profile_path  # Use our temporary profile
            )
        else:
            # Use consistent session name to preserve login
            session_name = "terminal_persistent"
            print(f"{Fore.BLUE}💾 Using persistent session: {session_name}")
            
            automator = WhatsAppAutomator(
                use_profile_cache=True,
                session_name=session_name
            )
        
        print(f"{Fore.BLUE}🔧 Setting up Chrome...")
        automator.setup_driver()
        
        print(f"{Fore.BLUE}🌐 Opening WhatsApp Web...")
        automator.open_whatsapp_web()
        
        print(f"{Fore.BLUE}📤 Sending message...")
        success = automator.send_message_to_number(phone_number, message)
        
        if success:
            print(f"\n{Fore.GREEN}🎉 SUCCESS!")
            print(f"{Fore.GREEN}✅ Message sent to {phone_number}")
            print(f"{Fore.GREEN}💬 Message: {message}")
        else:
            print(f"\n{Fore.RED}❌ FAILED!")
            print(f"{Fore.RED}Could not send message")
            return False
        
        print(f"\n{Fore.BLUE}⏳ Keeping browser open for 3 seconds...")
        time.sleep(3)
        
        print(f"{Fore.BLUE}🔒 Closing browser...")
        automator.close()
        
        # Clean up temporary profile if used
        if use_temp_profile:
            try:
                import shutil
                shutil.rmtree(profile_path)
                print(f"{Fore.BLUE}🗑️  Cleaned up temporary profile")
            except:
                pass
        
        return True
        
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}⚠️  Cancelled by user")
        try:
            automator.close()
        except:
            pass
        return False
        
    except Exception as e:
        print(f"\n{Fore.RED}❌ Error: {str(e)}")
        try:
            automator.close()
        except:
            pass
        return False

def main():
    """Main function"""
    parser = argparse.ArgumentParser(
        description="Terminal WhatsApp Sender - Independent of API server",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python terminal_send.py -n "+1234567890" -m "Hello!"
  python terminal_send.py -n "8778831896" -m "Test message"
  python terminal_send.py --temp -n "+1234567890" -m "Temporary profile"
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
        '--temp',
        help='Use temporary profile (requires QR scan each time)',
        action='store_true'
    )
    
    args = parser.parse_args()
    
    print_banner()
    
    # Get phone number and message
    if args.number and args.message:
        phone_number = args.number
        message = args.message
    else:
        print(f"{Fore.BLUE}📝 Enter message details:")
        phone_number = input(f"{Fore.CYAN}Phone number (with country code): {Style.RESET_ALL}").strip()
        message = input(f"{Fore.CYAN}Message: {Style.RESET_ALL}").strip()
    
    if not phone_number or not message:
        print(f"{Fore.RED}❌ Phone number and message are required")
        print(f"\n{Fore.CYAN}Usage: python terminal_send.py -n '+1234567890' -m 'Your message'")
        sys.exit(1)
    
    # Ensure phone number has + prefix
    if not phone_number.startswith('+'):
        phone_number = '+' + phone_number
    
    # Send message
    success = send_message_terminal(phone_number, message, use_temp_profile=args.temp)
    
    if success:
        print(f"\n{Fore.GREEN}✨ Message sent successfully!")
    else:
        print(f"\n{Fore.RED}💥 Failed to send message")
        sys.exit(1)

if __name__ == "__main__":
    main()