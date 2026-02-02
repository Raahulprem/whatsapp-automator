#!/usr/bin/env python3
"""
Debug test script to see exactly where the script might be hanging
"""
from whatsapp_automator import WhatsAppAutomator
from colorama import Fore
import time

def debug_whatsapp_flow():
    """Debug the WhatsApp flow step by step"""
    print(f"{Fore.BLUE}Starting debug test...")
    
    try:
        print(f"{Fore.BLUE}1. Creating automator...")
        automator = WhatsAppAutomator(use_profile_cache=True)
        print(f"{Fore.GREEN}✓ Automator created")
        
        print(f"{Fore.BLUE}2. Setting up driver...")
        automator.setup_driver()
        print(f"{Fore.GREEN}✓ Driver setup complete")
        
        print(f"{Fore.BLUE}3. Opening WhatsApp Web...")
        automator.driver.get("https://web.whatsapp.com")
        print(f"{Fore.GREEN}✓ WhatsApp Web URL loaded")
        
        print(f"{Fore.BLUE}4. Waiting 5 seconds for page to load...")
        time.sleep(5)
        
        print(f"{Fore.BLUE}5. Checking page title...")
        title = automator.driver.title
        print(f"{Fore.CYAN}Page title: {title}")
        
        print(f"{Fore.BLUE}6. Taking screenshot for debugging...")
        automator.driver.save_screenshot("debug_screenshot.png")
        print(f"{Fore.GREEN}✓ Screenshot saved as debug_screenshot.png")
        
        print(f"{Fore.BLUE}7. Checking for elements...")
        
        # Check for common elements
        try:
            # Check for QR code
            qr_elements = automator.driver.find_elements("css selector", 'canvas[aria-label*="Scan"]')
            if qr_elements:
                print(f"{Fore.YELLOW}🔍 Found QR code - login required")
            else:
                print(f"{Fore.BLUE}🔍 No QR code found")
        except Exception as e:
            print(f"{Fore.RED}Error checking for QR code: {e}")
        
        try:
            # Check for side panel (logged in)
            side_elements = automator.driver.find_elements("css selector", '[data-testid="side"]')
            if side_elements:
                print(f"{Fore.GREEN}🔍 Found side panel - might be logged in")
            else:
                print(f"{Fore.BLUE}🔍 No side panel found")
        except Exception as e:
            print(f"{Fore.RED}Error checking for side panel: {e}")
        
        print(f"{Fore.BLUE}8. Keeping browser open for 10 seconds for manual inspection...")
        time.sleep(10)
        
        print(f"{Fore.BLUE}9. Closing browser...")
        automator.close()
        print(f"{Fore.GREEN}✓ Debug test complete!")
        
        return True
        
    except Exception as e:
        print(f"{Fore.RED}✗ Error during debug: {str(e)}")
        try:
            automator.close()
        except:
            pass
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("WhatsApp Automator - Debug Test")
    print("=" * 60)
    
    success = debug_whatsapp_flow()
    
    if success:
        print(f"\n{Fore.GREEN}Debug test completed successfully!")
        print(f"{Fore.CYAN}Check debug_screenshot.png to see what WhatsApp Web looked like")
    else:
        print(f"\n{Fore.RED}Debug test failed!")