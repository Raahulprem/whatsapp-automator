#!/usr/bin/env python3
"""
Copy WhatsApp Login Data
Copy login session from one profile to another
"""
import os
import shutil
import glob
from colorama import Fore, init

# Initialize colorama
init(autoreset=True)

def copy_login_data(source_profile, target_profile):
    """Copy login data from source to target profile"""
    
    if not os.path.exists(source_profile):
        print(f"{Fore.RED}❌ Source profile doesn't exist: {source_profile}")
        return False
    
    # Create target profile directory
    os.makedirs(target_profile, exist_ok=True)
    
    # Important files/folders for WhatsApp login
    important_items = [
        "Default",
        "Local State", 
        "First Run"
    ]
    
    copied_items = []
    
    for item in important_items:
        source_item = os.path.join(source_profile, item)
        target_item = os.path.join(target_profile, item)
        
        if os.path.exists(source_item):
            try:
                if os.path.isdir(source_item):
                    if os.path.exists(target_item):
                        shutil.rmtree(target_item)
                    shutil.copytree(source_item, target_item)
                else:
                    shutil.copy2(source_item, target_item)
                copied_items.append(item)
            except Exception as e:
                print(f"{Fore.YELLOW}⚠️  Failed to copy {item}: {str(e)}")
    
    if copied_items:
        print(f"{Fore.GREEN}✅ Copied login data: {', '.join(copied_items)}")
        return True
    else:
        print(f"{Fore.RED}❌ No login data found to copy")
        return False

def main():
    """Copy login data to persistent profiles"""
    print(f"{Fore.CYAN}🔄 WhatsApp Login Data Copier")
    print("=" * 50)
    
    # Find source profile with login
    home_dir = os.path.expanduser("~")
    source_profile = os.path.join(home_dir, ".whatsapp_automator_profile")
    
    if not os.path.exists(source_profile):
        print(f"{Fore.RED}❌ No source profile found")
        return
    
    print(f"{Fore.BLUE}📂 Source profile: {source_profile}")
    
    # Target profiles for each script
    targets = {
        "terminal_persistent": os.path.join(home_dir, ".whatsapp_automator_profile_terminal_persistent"),
        "standalone_persistent": os.path.join(home_dir, ".whatsapp_automator_profile_standalone_persistent"), 
        "simple_persistent": os.path.join(home_dir, ".whatsapp_automator_profile_simple_persistent")
    }
    
    print(f"\n{Fore.BLUE}🎯 Copying login data to persistent profiles...")
    
    for name, target_path in targets.items():
        print(f"\n{Fore.CYAN}📋 {name}:")
        print(f"   📁 {target_path}")
        
        success = copy_login_data(source_profile, target_path)
        
        if success:
            print(f"   {Fore.GREEN}✅ Login copied successfully")
        else:
            print(f"   {Fore.RED}❌ Failed to copy login")
    
    print(f"\n{Fore.GREEN}🎉 Login copying complete!")
    print(f"\n{Fore.BLUE}💡 Now your terminal commands should remember login:")
    print(f"   • python terminal_send.py")
    print(f"   • python persistent_main.py") 
    print(f"   • python simple_main.py")

if __name__ == "__main__":
    main()