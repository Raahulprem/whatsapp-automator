#!/usr/bin/env python3
"""
Profile Usage Checker
Check which Chrome profiles are currently in use
"""
import os
import glob
from colorama import Fore, init
import config

# Initialize colorama
init(autoreset=True)

def check_profile_usage():
    """Check usage of all WhatsApp automator profiles"""
    print(f"{Fore.BLUE}🔍 Checking WhatsApp Automator Profile Usage")
    print("=" * 60)
    
    # Find all whatsapp automator profiles
    home_dir = os.path.expanduser("~")
    profile_pattern = os.path.join(home_dir, ".whatsapp_automator_profile*")
    profiles = glob.glob(profile_pattern)
    
    if not profiles:
        print(f"{Fore.YELLOW}No WhatsApp automator profiles found")
        return
    
    for profile_path in profiles:
        profile_name = os.path.basename(profile_path)
        is_in_use = config.is_profile_in_use(profile_path)
        
        status_color = Fore.RED if is_in_use else Fore.GREEN
        status_text = "IN USE" if is_in_use else "FREE"
        
        print(f"{status_color}{status_text:8} {Fore.CYAN}{profile_name}")
        print(f"         {Fore.BLUE}📁 {profile_path}")
        
        # Show lock files if in use
        if is_in_use:
            lock_files = ["SingletonLock", "SingletonSocket", "SingletonCookie"]
            for lock_file in lock_files:
                lock_path = os.path.join(profile_path, lock_file)
                if os.path.exists(lock_path):
                    print(f"         {Fore.RED}🔒 {lock_file}")
        
        print()
    
    print(f"{Fore.BLUE}💡 Profile Usage Tips:")
    print(f"   • API Server uses: .whatsapp_automator_profile")
    print(f"   • Standalone script uses: .whatsapp_automator_profile_standalone")
    print(f"   • Simple script uses: .whatsapp_automator_profile_simple")
    print(f"   • Each session can run independently")

def kill_chrome_processes():
    """Kill Chrome processes (use with caution)"""
    import subprocess
    
    print(f"{Fore.YELLOW}⚠️  This will kill ALL Chrome processes!")
    confirm = input(f"{Fore.CYAN}Continue? (y/N): ").strip().lower()
    
    if confirm != 'y':
        print(f"{Fore.BLUE}Cancelled")
        return
    
    try:
        # Kill Chrome processes
        subprocess.run(['pkill', '-f', 'chrome'], check=False)
        subprocess.run(['pkill', '-f', 'chromedriver'], check=False)
        print(f"{Fore.GREEN}✅ Chrome processes terminated")
        print(f"{Fore.YELLOW}Wait a few seconds before starting new sessions")
    except Exception as e:
        print(f"{Fore.RED}Error: {str(e)}")

def main():
    """Main function"""
    print(f"{Fore.CYAN}WhatsApp Automator - Profile Manager")
    print()
    
    while True:
        print(f"{Fore.BLUE}Options:")
        print(f"  1. Check profile usage")
        print(f"  2. Kill Chrome processes (use with caution)")
        print(f"  3. Exit")
        
        choice = input(f"\n{Fore.CYAN}Choose option (1-3): ").strip()
        
        if choice == '1':
            print()
            check_profile_usage()
        elif choice == '2':
            print()
            kill_chrome_processes()
        elif choice == '3':
            print(f"{Fore.GREEN}Goodbye!")
            break
        else:
            print(f"{Fore.RED}Invalid choice")
        
        print()

if __name__ == "__main__":
    main()