#!/usr/bin/env python3
"""
WhatsApp Automator - Usage Examples
This file demonstrates various ways to use the WhatsApp automation engine
"""
import time
from whatsapp_automator import WhatsAppAutomator
from colorama import Fore, init

# Initialize colorama
init(autoreset=True)

def example_single_message():
    """Example: Send a single message to one number"""
    print(f"{Fore.CYAN}Example 1: Single Message{Fore.RESET}")
    
    phone_number = "+1234567890"  # Replace with actual number
    message = "Hello! This is an automated message from WhatsApp Automator."
    
    with WhatsAppAutomator() as automator:
        automator.open_whatsapp_web()
        success = automator.send_message_to_number(phone_number, message)
        
        if success:
            print(f"{Fore.GREEN}✓ Message sent successfully!")
        else:
            print(f"{Fore.RED}✗ Failed to send message")

def example_multiple_messages():
    """Example: Send multiple messages to the same number"""
    print(f"{Fore.CYAN}Example 2: Multiple Messages to Same Number{Fore.RESET}")
    
    phone_number = "+1234567890"  # Replace with actual number
    messages = [
        "Hi there! 👋",
        "This is message 1",
        "This is message 2", 
        "Hope you're doing well!"
    ]
    
    with WhatsAppAutomator() as automator:
        automator.open_whatsapp_web()
        
        # Open chat once
        if automator.open_chat_by_number(phone_number):
            # Send multiple messages
            for i, message in enumerate(messages, 1):
                print(f"Sending message {i}/{len(messages)}")
                automator.send_message(message)
                time.sleep(2)  # Wait 2 seconds between messages
        else:
            print(f"{Fore.RED}✗ Failed to open chat")

def example_multiple_contacts():
    """Example: Send messages to multiple contacts"""
    print(f"{Fore.CYAN}Example 3: Multiple Contacts{Fore.RESET}")
    
    contacts = [
        {
            "number": "+1234567890",
            "message": "Hi John! This is an automated message."
        },
        {
            "number": "+0987654321", 
            "message": "Hi Jane! Hope you're doing well."
        }
        # Add more contacts as needed
    ]
    
    with WhatsAppAutomator() as automator:
        automator.open_whatsapp_web()
        
        for i, contact in enumerate(contacts, 1):
            print(f"Sending to contact {i}/{len(contacts)}: {contact['number']}")
            
            success = automator.send_message_to_number(
                contact['number'], 
                contact['message']
            )
            
            if success:
                print(f"{Fore.GREEN}✓ Sent to {contact['number']}")
            else:
                print(f"{Fore.RED}✗ Failed to send to {contact['number']}")
            
            # Wait between contacts to avoid rate limiting
            if i < len(contacts):
                print("Waiting 5 seconds before next contact...")
                time.sleep(5)

def example_with_custom_settings():
    """Example: Using custom settings"""
    print(f"{Fore.CYAN}Example 4: Custom Settings{Fore.RESET}")
    
    phone_number = "+1234567890"
    message = "This message was sent with custom settings!"
    
    # Create automator with custom settings
    automator = WhatsAppAutomator(
        headless=False,  # Set to True to run in background
        profile_path=None  # Add Chrome profile path if needed
    )
    
    try:
        automator.setup_driver()
        automator.open_whatsapp_web()
        
        success = automator.send_message_to_number(phone_number, message)
        
        if success:
            print(f"{Fore.GREEN}✓ Message sent with custom settings!")
        else:
            print(f"{Fore.RED}✗ Failed to send message")
            
        # Keep browser open longer to see result
        print("Keeping browser open for 10 seconds...")
        time.sleep(10)
        
    finally:
        automator.close()

def example_error_handling():
    """Example: Proper error handling"""
    print(f"{Fore.CYAN}Example 5: Error Handling{Fore.RESET}")
    
    phone_number = "+invalid_number"  # This will fail
    message = "This won't be sent due to invalid number"
    
    try:
        with WhatsAppAutomator() as automator:
            automator.open_whatsapp_web()
            
            # This will fail gracefully
            success = automator.send_message_to_number(phone_number, message)
            
            if not success:
                print(f"{Fore.YELLOW}As expected, invalid number failed")
                
    except Exception as e:
        print(f"{Fore.RED}Error occurred: {str(e)}")

def main():
    """Run all examples"""
    print(f"{Fore.BLUE}WhatsApp Automator - Usage Examples{Fore.RESET}")
    print("=" * 50)
    
    examples = [
        ("Single Message", example_single_message),
        ("Multiple Messages", example_multiple_messages), 
        ("Multiple Contacts", example_multiple_contacts),
        ("Custom Settings", example_with_custom_settings),
        ("Error Handling", example_error_handling)
    ]
    
    print(f"\n{Fore.YELLOW}Available examples:")
    for i, (name, _) in enumerate(examples, 1):
        print(f"  {i}. {name}")
    
    print(f"\n{Fore.YELLOW}Note: Update phone numbers in the code before running!")
    print(f"{Fore.YELLOW}These examples are for demonstration purposes only.")
    
    try:
        choice = input(f"\n{Fore.CYAN}Enter example number to run (1-{len(examples)}) or 'q' to quit: {Fore.RESET}")
        
        if choice.lower() == 'q':
            print("Goodbye!")
            return
            
        example_num = int(choice)
        if 1 <= example_num <= len(examples):
            name, func = examples[example_num - 1]
            print(f"\n{Fore.GREEN}Running: {name}{Fore.RESET}")
            print("-" * 30)
            func()
        else:
            print(f"{Fore.RED}Invalid choice. Please enter 1-{len(examples)}")
            
    except ValueError:
        print(f"{Fore.RED}Invalid input. Please enter a number.")
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}Operation cancelled by user")

if __name__ == "__main__":
    main()