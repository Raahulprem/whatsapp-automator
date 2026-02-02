#!/usr/bin/env python3
"""
WhatsApp Selector Debug Tool
Helps identify the correct selectors for message input box
"""
from whatsapp_automator import WhatsAppAutomator
from colorama import Fore
import time

def debug_selectors():
    """Debug and identify correct selectors"""
    print(f"{Fore.BLUE}🔍 WhatsApp Selector Debug Tool")
    print("=" * 50)
    
    phone_number = input(f"{Fore.CYAN}Enter a phone number to test: {Fore.RESET}").strip()
    if not phone_number:
        phone_number = "+917025650382"  # Default
    
    try:
        with WhatsAppAutomator(use_profile_cache=True) as automator:
            print(f"{Fore.BLUE}Opening WhatsApp Web...")
            automator.open_whatsapp_web()
            
            print(f"{Fore.BLUE}Opening chat with {phone_number}...")
            automator.open_chat_by_number(phone_number)
            
            print(f"{Fore.BLUE}Analyzing page elements...")
            
            # Find all contenteditable elements
            elements = automator.driver.find_elements("css selector", "[contenteditable='true']")
            print(f"\n{Fore.CYAN}Found {len(elements)} contenteditable elements:")
            
            for i, element in enumerate(elements):
                try:
                    tag = element.tag_name
                    data_testid = element.get_attribute("data-testid") or "None"
                    data_tab = element.get_attribute("data-tab") or "None"
                    role = element.get_attribute("role") or "None"
                    aria_label = element.get_attribute("aria-label") or "None"
                    class_name = element.get_attribute("class") or "None"
                    placeholder = element.get_attribute("placeholder") or "None"
                    
                    print(f"\n{Fore.YELLOW}Element {i+1}:")
                    print(f"  Tag: {tag}")
                    print(f"  data-testid: {data_testid}")
                    print(f"  data-tab: {data_tab}")
                    print(f"  role: {role}")
                    print(f"  aria-label: {aria_label}")
                    print(f"  placeholder: {placeholder}")
                    print(f"  class: {class_name[:100]}...")  # Truncate long class names
                    
                    # Check position/location
                    location = element.location
                    size = element.size
                    print(f"  Position: x={location['x']}, y={location['y']}")
                    print(f"  Size: {size['width']}x{size['height']}")
                    
                    # Check if it's visible
                    is_displayed = element.is_displayed()
                    is_enabled = element.is_enabled()
                    print(f"  Visible: {is_displayed}, Enabled: {is_enabled}")
                    
                except Exception as e:
                    print(f"  Error getting info: {str(e)}")
            
            # Try to identify the message box
            print(f"\n{Fore.GREEN}🎯 Identifying Message Box:")
            
            # Look for elements in footer area (where message box usually is)
            footer_elements = automator.driver.find_elements("css selector", "footer [contenteditable='true']")
            print(f"Footer contenteditable elements: {len(footer_elements)}")
            
            # Look for elements with data-tab="10" (typically message input)
            tab10_elements = automator.driver.find_elements("css selector", "[data-tab='10']")
            print(f"Elements with data-tab='10': {len(tab10_elements)}")
            
            # Look for elements with specific roles
            textbox_elements = automator.driver.find_elements("css selector", "[role='textbox']")
            print(f"Elements with role='textbox': {len(textbox_elements)}")
            
            print(f"\n{Fore.BLUE}Taking screenshot for manual inspection...")
            automator.driver.save_screenshot("selector_debug.png")
            print(f"{Fore.GREEN}Screenshot saved: selector_debug.png")
            
            print(f"\n{Fore.BLUE}Keeping browser open for 30 seconds for manual inspection...")
            print(f"{Fore.CYAN}You can manually inspect the page to identify the correct message box")
            time.sleep(30)
            
    except Exception as e:
        print(f"{Fore.RED}Error: {str(e)}")

if __name__ == "__main__":
    debug_selectors()