#!/usr/bin/env python3
"""
WhatsApp API Server Startup Script
Easy way to start the API server with proper configuration
"""
import os
import sys
import subprocess
from colorama import Fore, init

# Initialize colorama
init(autoreset=True)

def print_banner():
    """Print startup banner"""
    banner = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
║                WhatsApp Automation API Server                ║
║                                                              ║
║                   🚀 Starting Server... 🚀                   ║
╚══════════════════════════════════════════════════════════════╝{Fore.RESET}
"""
    print(banner)

def check_dependencies():
    """Check if required dependencies are installed"""
    required_packages = [
        "fastapi",
        "uvicorn", 
        "selenium",
        "pydantic"
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"{Fore.RED}❌ Missing dependencies: {', '.join(missing_packages)}")
        print(f"{Fore.YELLOW}Install with: pip install -r requirements.txt")
        return False
    
    print(f"{Fore.GREEN}✅ All dependencies installed")
    return True

def setup_environment():
    """Setup environment variables"""
    # Set default API key if not provided
    if not os.getenv("WHATSAPP_API_KEY"):
        os.environ["WHATSAPP_API_KEY"] = "demo-api-key-change-this"
        print(f"{Fore.YELLOW}⚠️  Using default API key. Change this in production!")
    
    api_key = os.getenv("WHATSAPP_API_KEY")
    host = os.getenv("API_HOST", "0.0.0.0")
    port = os.getenv("API_PORT", "8000")
    
    print(f"{Fore.CYAN}🔧 Configuration:")
    print(f"   Host: {host}")
    print(f"   Port: {port}")
    print(f"   API Key: {api_key[:10]}...")
    
    return host, port, api_key

def start_server():
    """Start the API server"""
    print(f"{Fore.BLUE}🚀 Starting WhatsApp API Server...")
    
    host, port, api_key = setup_environment()
    
    try:
        # Start uvicorn server
        cmd = [
            sys.executable, "-m", "uvicorn",
            "api_server:app",
            "--host", host,
            "--port", port,
            "--reload"
        ]
        
        print(f"{Fore.GREEN}📡 Server starting...")
        print(f"{Fore.GREEN}📚 API Documentation: http://localhost:{port}/docs")
        print(f"{Fore.GREEN}🔑 API Key: {api_key}")
        print(f"{Fore.YELLOW}Press Ctrl+C to stop")
        print("=" * 60)
        
        subprocess.run(cmd)
        
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}🛑 Server stopped by user")
    except Exception as e:
        print(f"\n{Fore.RED}❌ Error starting server: {str(e)}")

def main():
    """Main startup function"""
    print_banner()
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Setup and start server
    start_server()

if __name__ == "__main__":
    main()