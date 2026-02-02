"""
WhatsApp Web Automation Engine
Automates opening chats and sending messages via WhatsApp Web
"""
import time
import urllib.parse
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
import os
import stat
import platform
from colorama import Fore, Style, init
import config

# Initialize colorama for colored output
init(autoreset=True)

class WhatsAppAutomator:
    def __init__(self, headless=False, profile_path=None, use_profile_cache=True, session_name="default"):
        """
        Initialize the WhatsApp automator
        
        Args:
            headless (bool): Run browser in headless mode
            profile_path (str): Path to Chrome profile directory (if None, uses default cache)
            use_profile_cache (bool): Whether to use profile caching for persistent login
            session_name (str): Session name for multiple instances
        """
        self.driver = None
        self.wait = None
        self.headless = headless
        self.use_profile_cache = use_profile_cache and config.ENABLE_PROFILE_CACHE
        self.session_name = session_name
        
        # Determine profile path with conflict resolution
        if profile_path:
            self.profile_path = profile_path
        elif self.use_profile_cache:
            # Try default profile first
            default_profile = config.DEFAULT_PROFILE_DIR
            
            # If default profile is in use, create a session-specific one
            if config.is_profile_in_use(default_profile):
                print(f"{Fore.YELLOW}⚠️  Default profile in use, creating session-specific profile")
                self.profile_path = config.get_session_profile_dir(session_name)
            else:
                self.profile_path = default_profile
            
            # Ensure the profile directory exists
            if not os.path.exists(self.profile_path):
                os.makedirs(self.profile_path, exist_ok=True)
        else:
            self.profile_path = None
            
        self.is_logged_in = False
        
    def setup_driver(self):
        """Setup Chrome WebDriver with appropriate options"""
        print(f"{Fore.BLUE}Setting up Chrome WebDriver...")
        
        chrome_options = Options()
        
        # Add Chrome options
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--disable-plugins")
        chrome_options.add_argument("--disable-images")
        
        # Use Chrome profile for persistent login
        if self.profile_path:
            # Ensure the profile directory exists and has proper permissions
            if not os.path.exists(self.profile_path):
                os.makedirs(self.profile_path, exist_ok=True)
                print(f"{Fore.BLUE}Created profile directory: {self.profile_path}")
            
            chrome_options.add_argument(f"--user-data-dir={self.profile_path}")
            
            # Add Chrome options to improve session persistence and avoid conflicts
            chrome_options.add_argument("--no-first-run")
            chrome_options.add_argument("--no-default-browser-check")
            chrome_options.add_argument("--disable-default-apps")
            chrome_options.add_argument("--disable-background-timer-throttling")
            chrome_options.add_argument("--disable-backgrounding-occluded-windows")
            chrome_options.add_argument("--disable-renderer-backgrounding")
            chrome_options.add_argument("--disable-features=TranslateUI")
            chrome_options.add_argument("--disable-ipc-flooding-protection")
            chrome_options.add_argument("--disable-sync")  # Avoid Google account sync issues
            chrome_options.add_argument("--disable-web-security")  # For automation
            
            if self.use_profile_cache:
                print(f"{Fore.GREEN}💾 Using persistent login profile")
                print(f"{Fore.CYAN}📁 Profile: {self.profile_path}")
        else:
            print(f"{Fore.YELLOW}⚠️  Running without profile cache - will need QR scan")
            
        if self.headless:
            chrome_options.add_argument("--headless")
            
        # Setup ChromeDriver with better error handling
        try:
            print("Downloading/updating ChromeDriver...")
            driver_path = ChromeDriverManager().install()
            
            # Handle macOS specific issues
            if platform.system() == "Darwin":  # macOS
                # Check if the path points to the actual binary
                if os.path.isdir(driver_path):
                    # Find the actual chromedriver binary
                    for file in os.listdir(driver_path):
                        if file == "chromedriver":
                            driver_path = os.path.join(driver_path, file)
                            break
                
                # Ensure execute permissions
                if os.path.exists(driver_path):
                    os.chmod(driver_path, stat.S_IRWXU | stat.S_IRGRP | stat.S_IROTH)
            
            service = Service(driver_path)
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            
        except Exception as e:
            print(f"{Fore.YELLOW}ChromeDriver setup issue: {str(e)}")
            print(f"{Fore.BLUE}Trying system ChromeDriver...")
            try:
                # Try using system chromedriver if available
                self.driver = webdriver.Chrome(options=chrome_options)
            except Exception as e2:
                print(f"{Fore.RED}Failed to setup ChromeDriver: {str(e2)}")
                raise Exception("Could not setup ChromeDriver. Please ensure Chrome is installed.")
        
        # Configure timeouts
        self.driver.implicitly_wait(config.IMPLICIT_WAIT)
        self.driver.set_page_load_timeout(config.PAGE_LOAD_TIMEOUT)
        
        # Setup WebDriverWait
        self.wait = WebDriverWait(self.driver, config.IMPLICIT_WAIT)
        
        print(f"{Fore.GREEN}✓ WebDriver setup complete")
        
    def open_whatsapp_web(self):
        """Open WhatsApp Web and handle login (with caching support)"""
        print(f"{Fore.BLUE}Opening WhatsApp Web...")
        
        self.driver.get(config.WHATSAPP_WEB_URL)
        
        # Give it a moment to load
        time.sleep(3)
        
        # Check if already logged in (cached session)
        try:
            # Try multiple selectors to detect if logged in
            login_indicators = [
                config.SELECTORS['side_panel'],
                config.SELECTORS['chat_list'],
                '[data-testid="chat-list"]'
            ]
            
            for selector in login_indicators:
                try:
                    element = self.driver.find_element(By.CSS_SELECTOR, selector)
                    if element:
                        self.is_logged_in = True
                        print(f"{Fore.GREEN}✓ Already logged in (detected: {selector})")
                        return
                except NoSuchElementException:
                    continue
                    
        except Exception as e:
            print(f"{Fore.BLUE}Login check failed: {str(e)}")
        
        # Check if QR code is present (user needs to login)
        qr_found = False
        try:
            # Try different QR code selectors
            qr_selectors = [
                config.SELECTORS['qr_code'],
                config.SELECTORS['qr_code_alt'],
                'canvas',  # Fallback
                '[data-ref]'  # Another fallback
            ]
            
            for selector in qr_selectors:
                try:
                    qr_code = self.driver.find_element(By.CSS_SELECTOR, selector)
                    if qr_code:
                        qr_found = True
                        print(f"{Fore.YELLOW}🔐 Please scan the QR code with your phone to login...")
                        if self.use_profile_cache:
                            print(f"{Fore.CYAN}💡 This login will be saved for future use!")
                        break
                except NoSuchElementException:
                    continue
            
            if qr_found:
                # Wait for QR code to disappear (user logged in)
                print(f"{Fore.BLUE}⏳ Waiting for QR code scan (up to 60 seconds)...")
                
                # Extended wait for QR code scan
                wait_long = WebDriverWait(self.driver, 60)
                for selector in qr_selectors:
                    try:
                        wait_long.until(
                            EC.invisibility_of_element_located((By.CSS_SELECTOR, selector))
                        )
                        break
                    except TimeoutException:
                        continue
                        
                print(f"{Fore.GREEN}✓ QR code scanned successfully!")
            else:
                print(f"{Fore.BLUE}No QR code found, checking if already logged in...")
            
        except Exception as e:
            print(f"{Fore.YELLOW}QR code detection issue: {str(e)}")
            
        # Wait for login indicators to appear
        try:
            login_indicators = [
                config.SELECTORS['side_panel'],
                config.SELECTORS['chat_list'],
                '[data-testid="chat-list"]',
                '[aria-label="Chat list"]'
            ]
            
            login_detected = False
            for selector in login_indicators:
                try:
                    WebDriverWait(self.driver, 10).until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                    )
                    login_detected = True
                    print(f"{Fore.GREEN}✓ Successfully logged into WhatsApp Web (detected: {selector})")
                    break
                except TimeoutException:
                    continue
            
            if login_detected:
                self.is_logged_in = True
                if self.use_profile_cache:
                    print(f"{Fore.CYAN}💾 Login session cached for future use")
            else:
                raise Exception("Could not detect successful login to WhatsApp Web")
            
        except Exception as e:
            raise Exception(f"Failed to login to WhatsApp Web: {str(e)}")
            
    def open_chat_by_number(self, phone_number):
        """
        Open chat with a specific phone number
        
        Args:
            phone_number (str): Phone number with country code (e.g., "+1234567890")
        """
        # Clean phone number (remove spaces, dashes, etc.)
        clean_number = ''.join(filter(str.isdigit, phone_number.replace('+', '')))
        
        # Create WhatsApp URL with phone number
        whatsapp_url = f"https://web.whatsapp.com/send?phone={clean_number}"
        
        print(f"{Fore.BLUE}Opening chat with {phone_number}...")
        print(f"{Fore.CYAN}URL: {whatsapp_url}")
        
        # Navigate to the chat URL
        self.driver.get(whatsapp_url)
        
        # Give it time to load
        time.sleep(5)
        
        # Wait for the chat to load - try multiple selectors
        try:
            message_selectors = [
                config.SELECTORS['message_box'],
                '[data-testid="compose-box"]',
                '[contenteditable="true"]',
                'div[data-testid="conversation-compose-box-input"]',
                'div[data-tab="10"]'  # Alternative message box selector
            ]
            
            message_box_found = False
            for selector in message_selectors:
                try:
                    WebDriverWait(self.driver, 15).until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                    )
                    print(f"{Fore.GREEN}✓ Chat opened with {phone_number} (found: {selector})")
                    message_box_found = True
                    break
                except TimeoutException:
                    continue
            
            if not message_box_found:
                # Check if we're on a valid WhatsApp page
                current_url = self.driver.current_url
                print(f"{Fore.YELLOW}Current URL: {current_url}")
                
                # Take a screenshot for debugging
                try:
                    self.driver.save_screenshot("chat_debug.png")
                    print(f"{Fore.BLUE}Screenshot saved: chat_debug.png")
                except:
                    pass
                
                return False
                
            return True
            
        except Exception as e:
            print(f"{Fore.RED}✗ Failed to open chat with {phone_number}: {str(e)}")
            return False
            
    def send_message(self, message):
        """
        Send a message in the currently open chat
        
        Args:
            message (str): Message to send
        """
        try:
            print(f"{Fore.BLUE}Sending message: {message}")
            
            # Try message box selectors in priority order (NEVER the search box)
            message_selectors = [
                config.SELECTORS['message_box'],  # Primary: data-tab="10"
                config.SELECTORS['message_box_alt'],  # aria-label="Type a message"
                config.SELECTORS['message_box_footer'],  # In footer area
                config.SELECTORS['message_box_fallback'],  # Exclude search
                'div[contenteditable="true"][data-tab="10"]',  # Explicit data-tab
                'div[aria-label="Type a message"]',  # Explicit aria-label
                'footer div[contenteditable="true"][role="textbox"]'  # Footer + role
            ]
            
            message_box = None
            for selector in message_selectors:
                try:
                    message_box = WebDriverWait(self.driver, 10).until(
                        EC.element_to_be_clickable((By.CSS_SELECTOR, selector))
                    )
                    print(f"{Fore.CYAN}Found message box: {selector}")
                    break
                except TimeoutException:
                    continue
            
            if not message_box:
                print(f"{Fore.RED}Could not find message input box")
                # Take screenshot for debugging
                try:
                    self.driver.save_screenshot("message_box_debug.png")
                    print(f"{Fore.BLUE}Debug screenshot saved: message_box_debug.png")
                except:
                    pass
                return False
            
            # Verify we're in a chat (not search area)
            try:
                chat_header = self.driver.find_element(By.CSS_SELECTOR, config.SELECTORS['chat_header'])
                if not chat_header:
                    print(f"{Fore.RED}Not in a chat conversation")
                    return False
            except NoSuchElementException:
                print(f"{Fore.YELLOW}Warning: Could not verify chat header")
            
            # Scroll to message box if needed
            self.driver.execute_script("arguments[0].scrollIntoView(true);", message_box)
            time.sleep(0.5)
            
            # Click on the message box to focus
            message_box.click()
            time.sleep(1)
            
            # Double-check: ensure we didn't select the search box
            data_tab = message_box.get_attribute("data-tab")
            aria_label = message_box.get_attribute("aria-label") or ""
            
            if data_tab == "3" or "Search" in aria_label:
                print(f"{Fore.RED}Error: Search box selected instead of message box!")
                print(f"{Fore.RED}  data-tab: {data_tab}, aria-label: {aria_label}")
                return False
            
            print(f"{Fore.GREEN}✓ Correct message box selected (data-tab: {data_tab})")
            
            # Clear any existing text and type the message
            message_box.clear()
            
            # Handle special characters and emojis
            try:
                # Try direct send first
                message_box.send_keys(message)
            except Exception as e:
                if "BMP" in str(e):
                    print(f"{Fore.YELLOW}⚠️  Emoji detected, using alternative method...")
                    # Use JavaScript to set the value for emojis
                    self.driver.execute_script(
                        "arguments[0].innerHTML = arguments[1];",
                        message_box, message
                    )
                    # Trigger input event
                    self.driver.execute_script(
                        "arguments[0].dispatchEvent(new Event('input', {bubbles: true}));",
                        message_box
                    )
                else:
                    raise e
            
            # Wait a bit before sending
            time.sleep(config.DEFAULT_MESSAGE_DELAY)
            
            # Try to find and click send button first
            send_button = None
            send_selectors = [
                config.SELECTORS['send_button'],
                '[data-testid="send"]',
                '[aria-label="Send"]',
                'button[aria-label="Send"]'
            ]
            
            for selector in send_selectors:
                try:
                    send_button = self.driver.find_element(By.CSS_SELECTOR, selector)
                    if send_button and send_button.is_enabled():
                        send_button.click()
                        print(f"{Fore.GREEN}✓ Message sent via send button")
                        return True
                except NoSuchElementException:
                    continue
            
            # Fallback: use Enter key
            message_box.send_keys(Keys.ENTER)
            print(f"{Fore.GREEN}✓ Message sent via Enter key")
            return True
            
        except Exception as e:
            print(f"{Fore.RED}✗ Failed to send message: {str(e)}")
            return False
            
    def send_message_to_number(self, phone_number, message):
        """
        Complete workflow: Open chat with number and send message
        
        Args:
            phone_number (str): Phone number with country code
            message (str): Message to send
        """
        if not self.is_logged_in:
            print(f"{Fore.RED}✗ Please login to WhatsApp Web first")
            return False
            
        # Open chat with the number
        if self.open_chat_by_number(phone_number):
            # Send the message
            return self.send_message(message)
        return False
        
    def close(self):
        """Close the WebDriver"""
        if self.driver:
            print(f"{Fore.BLUE}Closing browser...")
            self.driver.quit()
            print(f"{Fore.GREEN}✓ Browser closed")
            
    def __enter__(self):
        """Context manager entry"""
        self.setup_driver()
        return self
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.close()


def main():
    """Example usage of the WhatsApp Automator"""
    # Example phone number and message
    phone_number = input("Enter phone number (with country code, e.g., +1234567890): ").strip()
    message = input("Enter message to send: ").strip()
    
    if not phone_number or not message:
        print(f"{Fore.RED}Please provide both phone number and message")
        return
        
    # Use context manager for automatic cleanup
    with WhatsAppAutomator() as automator:
        # Open WhatsApp Web and login
        automator.open_whatsapp_web()
        
        # Send message to the specified number
        success = automator.send_message_to_number(phone_number, message)
        
        if success:
            print(f"{Fore.GREEN}Message sent successfully!")
        else:
            print(f"{Fore.RED}Failed to send message")
            
        # Keep browser open for a few seconds to see the result
        print("Keeping browser open for 5 seconds...")
        time.sleep(5)


if __name__ == "__main__":
    main()