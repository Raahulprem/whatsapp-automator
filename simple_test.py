#!/usr/bin/env python3
"""
Simple test script to debug issues
"""
from whatsapp_automator import WhatsAppAutomator
from colorama import Fore
import sys

def test_driver_setup():
    """Test just the driver setup"""
    print(f"{Fore.BLUE}Testing WebDriver setup...")
    
    try:
        automator = WhatsAppAutomator(use_profile_cache=True)
        print(f"{Fore.GREEN}✓ Automator created")
        
        print(f"{Fore.BLUE}Setting up driver...")
        automator.setup_driver()
        print(f"{Fore.GREEN}✓ Driver setup complete")
        
        print(f"{Fore.BLUE}Opening Google (test)...")
        automator.driver.get("https://www.google.com")
        print(f"{Fore.GREEN}✓ Google opened successfully")
        
        print(f"{Fore.BLUE}Closing driver...")
        automator.close()
        print(f"{Fore.GREEN}✓ All tests passed!")
        
        return True
        
    except Exception as e:
        print(f"{Fore.RED}✗ Error: {str(e)}")
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("WhatsApp Automator - Simple Test")
    print("=" * 50)
    
    success = test_driver_setup()
    
    if success:
        print(f"\n{Fore.GREEN}🎉 Basic functionality works!")
        print(f"{Fore.CYAN}Try running: python main.py")
    else:
        print(f"\n{Fore.RED}💥 There's an issue with the setup")
        sys.exit(1)