#!/usr/bin/env python3
"""
WhatsApp Automator - Profile Cache Manager
Utility to manage cached login sessions
"""
import os
import shutil
import argparse
from colorama import Fore, Style, init
import config

# Initialize colorama
init(autoreset=True)

def print_banner():
    """Print cache manager banner"""
    banner = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
║                  WhatsApp Cache Manager                      ║
║                                                              ║
║               Manage cached login sessions                   ║
╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
"""
    print(banner)

def check_cache_status():
    """Check if cache exists and show info"""
    cache_dir = config.DEFAULT_PROFILE_DIR
    
    print(f"{Fore.BLUE}📁 Cache Location: {cache_dir}")
    
    if os.path.exists(cache_dir):
        # Get cache size
        total_size = 0
        file_count = 0
        for dirpath, dirnames, filenames in os.walk(cache_dir):
            for f in filenames:
                fp = os.path.join(dirpath, f)
                total_size += os.path.getsize(fp)
                file_count += 1
        
        size_mb = total_size / (1024 * 1024)
        
        print(f"{Fore.GREEN}✅ Cache Status: EXISTS")
        print(f"{Fore.BLUE}📊 Cache Size: {size_mb:.2f} MB ({file_count} files)")
        
        # Check if it looks like a valid Chrome profile
        profile_files = ['Default', 'Local State', 'First Run']
        valid_profile = any(os.path.exists(os.path.join(cache_dir, f)) for f in profile_files)
        
        if valid_profile:
            print(f"{Fore.GREEN}🔒 Login Status: LIKELY CACHED")
        else:
            print(f"{Fore.YELLOW}⚠️  Login Status: UNKNOWN (may need QR scan)")
            
        return True
    else:
        print(f"{Fore.RED}❌ Cache Status: NOT FOUND")
        print(f"{Fore.YELLOW}🔐 Login Status: WILL REQUIRE QR SCAN")
        return False

def clear_cache():
    """Clear the cached profile"""
    cache_dir = config.DEFAULT_PROFILE_DIR
    
    if os.path.exists(cache_dir):
        try:
            shutil.rmtree(cache_dir)
            print(f"{Fore.GREEN}✅ Cache cleared successfully")
            print(f"{Fore.YELLOW}🔐 Next login will require QR scan")
            return True
        except Exception as e:
            print(f"{Fore.RED}❌ Error clearing cache: {str(e)}")
            return False
    else:
        print(f"{Fore.YELLOW}⚠️  No cache to clear")
        return True

def backup_cache(backup_path):
    """Backup the cached profile"""
    cache_dir = config.DEFAULT_PROFILE_DIR
    
    if not os.path.exists(cache_dir):
        print(f"{Fore.RED}❌ No cache to backup")
        return False
    
    try:
        shutil.copytree(cache_dir, backup_path)
        print(f"{Fore.GREEN}✅ Cache backed up to: {backup_path}")
        return True
    except Exception as e:
        print(f"{Fore.RED}❌ Error backing up cache: {str(e)}")
        return False

def restore_cache(backup_path):
    """Restore cached profile from backup"""
    cache_dir = config.DEFAULT_PROFILE_DIR
    
    if not os.path.exists(backup_path):
        print(f"{Fore.RED}❌ Backup not found: {backup_path}")
        return False
    
    try:
        # Remove existing cache
        if os.path.exists(cache_dir):
            shutil.rmtree(cache_dir)
        
        # Restore from backup
        shutil.copytree(backup_path, cache_dir)
        print(f"{Fore.GREEN}✅ Cache restored from: {backup_path}")
        return True
    except Exception as e:
        print(f"{Fore.RED}❌ Error restoring cache: {str(e)}")
        return False

def main():
    """Main cache manager function"""
    parser = argparse.ArgumentParser(
        description="WhatsApp Automator - Profile Cache Manager",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cache_manager.py --status                  # Check cache status
  python cache_manager.py --clear                   # Clear cached login
  python cache_manager.py --backup ./my_backup      # Backup cache
  python cache_manager.py --restore ./my_backup     # Restore cache
        """
    )
    
    parser.add_argument(
        '--status',
        help='Show cache status and information',
        action='store_true'
    )
    
    parser.add_argument(
        '--clear',
        help='Clear cached login (will require QR scan next time)',
        action='store_true'
    )
    
    parser.add_argument(
        '--backup',
        help='Backup cache to specified directory',
        type=str,
        metavar='BACKUP_PATH'
    )
    
    parser.add_argument(
        '--restore',
        help='Restore cache from specified backup',
        type=str,
        metavar='BACKUP_PATH'
    )
    
    args = parser.parse_args()
    
    print_banner()
    
    # If no arguments, show status by default
    if not any([args.status, args.clear, args.backup, args.restore]):
        args.status = True
    
    if args.status:
        print(f"{Fore.BLUE}📊 Checking cache status...\n")
        check_cache_status()
    
    if args.clear:
        print(f"\n{Fore.BLUE}🗑️  Clearing cache...\n")
        clear_cache()
    
    if args.backup:
        print(f"\n{Fore.BLUE}💾 Backing up cache...\n")
        backup_cache(args.backup)
    
    if args.restore:
        print(f"\n{Fore.BLUE}📥 Restoring cache...\n")
        restore_cache(args.restore)
    
    print(f"\n{Fore.GREEN}🎉 Cache management complete!")

if __name__ == "__main__":
    main()