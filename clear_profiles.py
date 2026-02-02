#!/usr/bin/env python3
"""
Clear All WhatsApp Profiles
Remove all saved login sessions and force fresh QR code scan
"""
import os
import shutil
import glob
from colorama import Fore, init

# Initialize colorama
init(autoreset=True)

def clear_all_profiles():
    """Remove all WhatsApp profiles"""
    home_dir = os.path.expanduser("~")
    profile_pattern = os.path.join(home_dir, ".whatsapp_automator_profile*")
    profiles = glob.glob(profile_pattern)
    
    if not profiles:
        print(f"{Fore.YELLOW}📭 No profiles found to clear")
        return 0
    
    print(f"{Fore.CYAN}🔍 Found {len(profiles)} profile(s) to remove:")
    
    for profile_path in sorted(profiles):
        profile_name = os.path.basename(profile_path)
        print(f"   📁 {profile_name}")
    
    print(f"\n{Fore.YELLOW}⚠️  WARNING: This will delete ALL saved WhatsApp login data!")
    print(f"{Fore.YELLOW}   You'll need to scan QR code again for each method you use.")
    
    response = input(f"\n{Fore.CYAN}Are you sure you want to clear all profiles? (yes/no): ").lower().strip()
    
    if response not in ['yes', 'y']:
        print(f"{Fore.BLUE}❌ Operation cancelled")
        return 0
    
    print(f"\n{Fore.RED}🗑️  Clearing profiles...")
    
    removed_count = 0
    failed_count = 0
    
    for profile_path in profiles:
        profile_name = os.path.basename(profile_path)
        
        try:
            if os.path.isdir(profile_path):
                shutil.rmtree(profile_path)
            else:
                os.remove(profile_path)
            
            print(f"{Fore.GREEN}✅ Removed: {profile_name}")
            removed_count += 1
            
        except Exception as e:
            print(f"{Fore.RED}❌ Failed to remove {profile_name}: {str(e)}")
            failed_count += 1
    
    print(f"\n{Fore.CYAN}📊 Summary:")
    print(f"   ✅ Removed: {removed_count}")
    print(f"   ❌ Failed: {failed_count}")
    
    if removed_count > 0:
        print(f"\n{Fore.GREEN}🎉 Profile clearing complete!")
        print(f"\n{Fore.BLUE}💡 Next steps:")
        print(f"   1. Run any command (API server or terminal)")
        print(f"   2. Scan QR code when prompted")
        print(f"   3. Login will be saved for future use")
        
        print(f"\n{Fore.CYAN}🖥️  Available commands:")
        print(f"   • python start_api.py")
        print(f"   • python terminal_send.py -n 'NUMBER' -m 'MESSAGE'")
        print(f"   • python persistent_main.py -n 'NUMBER' -m 'MESSAGE'")
        print(f"   • python simple_main.py -n 'NUMBER' -m 'MESSAGE'")
    
    return removed_count

def clear_specific_profile():
    """Remove a specific profile interactively"""
    home_dir = os.path.expanduser("~")
    profile_pattern = os.path.join(home_dir, ".whatsapp_automator_profile*")
    profiles = glob.glob(profile_pattern)
    
    if not profiles:
        print(f"{Fore.YELLOW}📭 No profiles found")
        return
    
    print(f"{Fore.CYAN}📋 Available profiles:")
    for i, profile_path in enumerate(sorted(profiles), 1):
        profile_name = os.path.basename(profile_path)
        print(f"   {i}. {profile_name}")
    
    try:
        choice = input(f"\n{Fore.CYAN}Enter profile number to remove (or 'all' for all): ").strip()
        
        if choice.lower() == 'all':
            clear_all_profiles()
            return
        
        choice_num = int(choice)
        if 1 <= choice_num <= len(profiles):
            profile_to_remove = sorted(profiles)[choice_num - 1]
            profile_name = os.path.basename(profile_to_remove)
            
            confirm = input(f"{Fore.YELLOW}Remove '{profile_name}'? (yes/no): ").lower().strip()
            if confirm in ['yes', 'y']:
                shutil.rmtree(profile_to_remove)
                print(f"{Fore.GREEN}✅ Removed: {profile_name}")
            else:
                print(f"{Fore.BLUE}❌ Operation cancelled")
        else:
            print(f"{Fore.RED}❌ Invalid choice")
            
    except ValueError:
        print(f"{Fore.RED}❌ Invalid input")
    except Exception as e:
        print(f"{Fore.RED}❌ Error: {str(e)}")

def main():
    """Command line profile management"""
    import sys
    
    if len(sys.argv) > 1:
        action = sys.argv[1].lower()
        
        if action in ['clear', 'all', 'remove']:
            print(f"{Fore.CYAN}🗑️  Clearing ALL WhatsApp Profiles")
            print("=" * 50)
            clear_all_profiles_force()
        elif action in ['list', 'show', 'check']:
            os.system('python check_logins.py')
        else:
            print_usage()
    else:
        print_usage()

def print_usage():
    """Print usage instructions"""
    print(f"{Fore.CYAN}🗑️  WhatsApp Profile Cleaner")
    print("=" * 50)
    print(f"\n{Fore.BLUE}Usage:")
    print(f"   python clear_profiles.py clear    # Remove ALL profiles")
    print(f"   python clear_profiles.py list     # Show current profiles")
    print()
    print(f"{Fore.YELLOW}⚠️  'clear' will delete all saved login data!")
    print(f"{Fore.BLUE}💡 You can also run: python check_logins.py")

def clear_all_profiles_force():
    """Remove all WhatsApp profiles without confirmation"""
    home_dir = os.path.expanduser("~")
    profile_pattern = os.path.join(home_dir, ".whatsapp_automator_profile*")
    profiles = glob.glob(profile_pattern)
    
    if not profiles:
        print(f"{Fore.YELLOW}📭 No profiles found to clear")
        return 0
    
    print(f"{Fore.CYAN}🔍 Found {len(profiles)} profile(s):")
    
    for profile_path in sorted(profiles):
        profile_name = os.path.basename(profile_path)
        print(f"   📁 {profile_name}")
    
    print(f"\n{Fore.RED}🗑️  Removing profiles...")
    
    removed_count = 0
    failed_count = 0
    
    for profile_path in profiles:
        profile_name = os.path.basename(profile_path)
        
        try:
            if os.path.isdir(profile_path):
                shutil.rmtree(profile_path)
            else:
                os.remove(profile_path)
            
            print(f"{Fore.GREEN}✅ Removed: {profile_name}")
            removed_count += 1
            
        except Exception as e:
            print(f"{Fore.RED}❌ Failed to remove {profile_name}: {str(e)}")
            failed_count += 1
    
    print(f"\n{Fore.CYAN}📊 Summary:")
    print(f"   ✅ Removed: {removed_count}")
    print(f"   ❌ Failed: {failed_count}")
    
    if removed_count > 0:
        print(f"\n{Fore.GREEN}🎉 All profiles cleared!")
        print(f"\n{Fore.BLUE}💡 Next steps:")
        print(f"   1. Run any command to create fresh profile")
        print(f"   2. Scan QR code when prompted")
        print(f"   3. Login will be saved for future use")
        
        print(f"\n{Fore.CYAN}🖥️  Available commands:")
        print(f"   • python start_api.py")
        print(f"   • python terminal_send.py -n 'NUMBER' -m 'MESSAGE'")
        print(f"   • python persistent_main.py -n 'NUMBER' -m 'MESSAGE'")
    
    return removed_count

if __name__ == "__main__":
    main()