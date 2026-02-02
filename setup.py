#!/usr/bin/env python3
"""
WhatsApp Automator Setup Script
Quick setup and verification for the WhatsApp automation engine
"""
import subprocess
import sys
import os
from pathlib import Path

def print_banner():
    """Print setup banner"""
    print("="*60)
    print("🤖 WhatsApp Web Automator - Setup Script")
    print("="*60)

def check_python_version():
    """Check if Python version is compatible"""
    print("🔍 Checking Python version...")
    
    if sys.version_info < (3, 7):
        print("❌ Error: Python 3.7 or higher is required")
        print(f"   Current version: {sys.version}")
        return False
    
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro} is compatible")
    return True

def install_dependencies():
    """Install required Python packages"""
    print("\n📦 Installing dependencies...")
    
    try:
        # Check if requirements.txt exists
        if not Path("requirements.txt").exists():
            print("❌ Error: requirements.txt not found")
            return False
        
        # Install requirements
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"],
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            print("✅ Dependencies installed successfully")
            return True
        else:
            print("❌ Error installing dependencies:")
            print(result.stderr)
            return False
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

def check_chrome():
    """Check if Chrome browser is available"""
    print("\n🌐 Checking Chrome browser...")
    
    # Common Chrome paths for different OS
    chrome_paths = [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",  # macOS
        "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",    # Windows
        "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe",  # Windows 32-bit
        "/usr/bin/google-chrome",  # Linux
        "/usr/bin/chromium-browser",  # Linux (Chromium)
    ]
    
    chrome_found = False
    for path in chrome_paths:
        if os.path.exists(path):
            print(f"✅ Chrome found at: {path}")
            chrome_found = True
            break
    
    if not chrome_found:
        print("⚠️  Chrome browser not found in common locations")
        print("   Please make sure Google Chrome is installed")
        print("   The script will attempt to find Chrome automatically when running")
    
    return True

def create_env_file():
    """Create .env file from example if it doesn't exist"""
    print("\n📋 Setting up environment file...")
    
    if Path(".env").exists():
        print("✅ .env file already exists")
    else:
        if Path(".env.example").exists():
            try:
                # Copy .env.example to .env
                with open(".env.example", "r") as src, open(".env", "w") as dst:
                    dst.write(src.read())
                print("✅ Created .env file from .env.example")
                print("   You can edit .env to customize settings")
            except Exception as e:
                print(f"⚠️  Could not create .env file: {str(e)}")
        else:
            print("⚠️  .env.example not found, skipping .env creation")
    
    return True

def run_test():
    """Run a basic test to verify setup"""
    print("\n🧪 Running basic test...")
    
    try:
        # Try importing the main module
        import whatsapp_automator
        print("✅ WhatsApp automator module imports successfully")
        
        # Try importing dependencies
        import selenium
        from webdriver_manager.chrome import ChromeDriverManager
        import colorama
        
        print("✅ All dependencies are working")
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {str(e)}")
        print("   Try running: pip install -r requirements.txt")
        return False
    except Exception as e:
        print(f"❌ Test error: {str(e)}")
        return False

def print_usage_instructions():
    """Print usage instructions"""
    print("\n" + "="*60)
    print("🎉 Setup Complete! Here's how to use the automator:")
    print("="*60)
    print()
    print("📱 Interactive Mode (Recommended for beginners):")
    print("   python main.py")
    print()
    print("⚡ Command Line Mode:")
    print('   python main.py --number "+1234567890" --message "Hello!"')
    print()
    print("📚 View Examples:")
    print("   python examples.py")
    print()
    print("📖 Read Documentation:")
    print("   Open README.md for detailed instructions")
    print()
    print("⚠️  Important Notes:")
    print("   • You'll need to scan QR code on first use")
    print("   • Use valid phone numbers with country codes")
    print("   • Respect WhatsApp's Terms of Service")
    print()

def main():
    """Main setup function"""
    print_banner()
    
    all_checks_passed = True
    
    # Run all setup checks
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", install_dependencies),
        ("Chrome Browser", check_chrome),
        ("Environment File", create_env_file),
        ("Basic Test", run_test),
    ]
    
    for check_name, check_func in checks:
        if not check_func():
            all_checks_passed = False
            break
    
    if all_checks_passed:
        print_usage_instructions()
        print("🚀 You're all set! Happy automating!")
    else:
        print("\n❌ Setup incomplete. Please fix the errors above and try again.")
        sys.exit(1)

if __name__ == "__main__":
    main()