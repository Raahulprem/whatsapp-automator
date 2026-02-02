"""
Configuration settings for WhatsApp Automator
"""
import os
from dotenv import load_dotenv

load_dotenv()

# WhatsApp Web URL
WHATSAPP_WEB_URL = "https://web.whatsapp.com"

# Selenium settings
CHROME_HEADLESS = False  # Set to True to run in background
IMPLICIT_WAIT = 10  # seconds to wait for elements
PAGE_LOAD_TIMEOUT = 30  # seconds

# Message settings
DEFAULT_MESSAGE_DELAY = 2  # seconds between typing and sending

# File paths
CHROME_PROFILE_PATH = os.getenv('CHROME_PROFILE_PATH', None)  # Optional: Use existing Chrome profile

# Profile settings for persistent login
import uuid
import tempfile

DEFAULT_PROFILE_DIR = os.path.join(os.path.expanduser("~"), ".whatsapp_automator_profile")
ENABLE_PROFILE_CACHE = True  # Set to False to disable profile caching

# Create a unique profile directory for each session to avoid conflicts
def get_unique_profile_dir():
    """Generate a unique profile directory to avoid conflicts with running Chrome instances"""
    return os.path.join(tempfile.gettempdir(), f"whatsapp_automator_{uuid.uuid4().hex[:8]}")

def get_session_profile_dir(session_name="default"):
    """Get a session-specific profile directory"""
    return os.path.join(os.path.expanduser("~"), f".whatsapp_automator_profile_{session_name}")

def is_profile_in_use(profile_path):
    """Check if a Chrome profile is currently in use"""
    if not os.path.exists(profile_path):
        return False
    
    # Check for lock files that indicate Chrome is running
    lock_files = ["SingletonLock", "SingletonSocket", "SingletonCookie"]
    for lock_file in lock_files:
        lock_path = os.path.join(profile_path, lock_file)
        if os.path.exists(lock_path):
            return True
    return False

# Selectors (these may need updates if WhatsApp changes their UI)
SELECTORS = {
    'search_box': '[data-testid="chat-list-search"]',
    'chat_item': '[data-testid="list-item-"]',
    'message_box': 'div[contenteditable="true"][data-tab="10"]',  # Specific message input
    'message_box_alt': 'div[contenteditable="true"][aria-label="Type a message"]',  # By aria-label
    'message_box_footer': 'footer div[contenteditable="true"]',  # In footer area
    'message_box_fallback': 'div[contenteditable="true"]:not([data-tab="3"]):not([aria-label*="Search"])',  # Not search
    'send_button': 'button[data-testid="send"]',
    'send_button_alt': 'span[data-testid="send"]',
    'qr_code': 'canvas[aria-label*="Scan"]',  # More flexible QR code selector
    'qr_code_alt': 'div[data-ref]',  # Alternative QR code selector
    'side_panel': '[data-testid="side"]',
    'chat_list': '[aria-label="Chat list"]',  # Alternative to side panel
    'main_panel': 'div[data-testid="conversation-panel-wrapper"]',  # Chat area
    'chat_header': '[data-testid="conversation-header"]'  # Indicates chat is open
}