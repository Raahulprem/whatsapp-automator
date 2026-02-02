#!/usr/bin/env python3
"""
WhatsApp Login Status Checker
Check which profiles have saved login sessions
"""
import os
import glob
from colorama import Fore, init

# Initialize colorama
init(autoreset=True)

def check_whatsapp_login(profile_path):
    """Check if a profile has WhatsApp login data"""
    if not os.path.exists(profile_path):
        return False, "Profile doesn't exist"
    
    # Check for WhatsApp-specific indicators
    indicators = [
        "Default/Local Storage/leveldb",
        "Default/Session Storage", 
        "Default/Cookies",
        "Default/Preferences"
    ]
    
    found_indicators = []
    for indicator in indicators:
        indicator_path = os.path.join(profile_path, indicator)
        if os.path.exists(indicator_path):
            found_indicators.append(indicator)
    
    if len(found_indicators) >= 2:
        return True, f"Likely logged in ({len(found_indicators)}/4 indicators found)"
    elif len(found_indicators) >= 1:
        return True, f"Partially logged in ({len(found_indicators)}/4 indicators found)"
    else:
        return False, "No login data found"

def main():
    """Check all WhatsApp profiles"""
    print(f"{Fore.CYAN}🔍 WhatsApp Login Status Checker")
    print("=" * 60)
    
    # Find all WhatsApp profiles
    home_dir = os.path.expanduser("~")
    profile_pattern = os.path.join(home_dir, ".whatsapp_automator_profile*")
    profiles = glob.glob(profile_pattern)
    
    if not profiles:
        print(f"{Fore.YELLOW}No WhatsApp profiles found")
        print(f"{Fore.BLUE}💡 Profiles will be created when you first run the automation")
        return
    
    print(f"Found {len(profiles)} profile(s):\n")
    
    for profile_path in sorted(profiles):
        profile_name = os.path.basename(profile_path)
        has_login, details = check_whatsapp_login(profile_path)
        
        # Color coding
        if has_login:
            status_color = Fore.GREEN
            status_icon = "✅"
        else:
            status_color = Fore.RED  
            status_icon = "❌"
        
        print(f"{status_color}{status_icon} {profile_name}")
        print(f"   {Fore.BLUE}📁 {profile_path}")
        print(f"   {Fore.CYAN}📊 {details}")
        print()
    
    print(f"{Fore.BLUE}💡 Profile Usage:")
    print(f"   • API Server: .whatsapp_automator_profile")
    print(f"   • Terminal Commands: .whatsapp_automator_profile_terminal_persistent")
    print(f"   • Standalone Script: .whatsapp_automator_profile_standalone_persistent")
    print(f"   • Simple Script: .whatsapp_automator_profile_simple_persistent")
    print()
    print(f"{Fore.YELLOW}⚠️  If you see 'No login data', you'll need to scan QR code once")
    print(f"{Fore.GREEN}✅ If you see 'Likely logged in', no QR scan needed")

if __name__ == "__main__":
    main()