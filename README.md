# WhatsApp Web Automator 🤖📱

A powerful Python automation engine that can interact with WhatsApp Web to send messages to any phone number automatically. This tool uses Selenium WebDriver to automate browser interactions with WhatsApp Web.

## ✨ Features

- 🔗 **Direct Number Messaging**: Send messages to any phone number without adding contacts
- 🚀 **Easy Setup**: Simple installation and configuration
- 🎯 **Multiple Modes**: Interactive mode and command-line mode
- 🔒 **Secure**: Uses your existing WhatsApp Web session
- 🎨 **User-Friendly**: Colored output and clear status messages
- ⚡ **Fast**: Automated workflow for quick message sending

## 🛠️ Installation

### Prerequisites

- Python 3.7 or higher
- Google Chrome browser
- Active WhatsApp account

### Setup Steps

1. **Clone or download this project**

```bash
cd whatsapp-automator
```

2. **Install required dependencies**

```bash
pip install -r requirements.txt
```

3. **Optional: Configure environment variables**

```bash
cp .env.example .env
# Edit .env file if you want to use a specific Chrome profile
```

## 🚀 Usage

### Interactive Mode (Recommended for beginners)

Run the script without any arguments to use the interactive mode:

```bash
python main.py
```

The script will ask you for:

- Phone number (with country code, e.g., +1234567890)
- Message to send
- Confirmation before sending

### Command Line Mode

For automated scripts or quick usage:

```bash
# Basic usage
python main.py --number "+1234567890" --message "Hello from WhatsApp Automator!"

# Skip confirmation prompt
python main.py -n "+1234567890" -m "Hello!" --no-confirm

# Run in headless mode (browser in background)
python main.py -n "+1234567890" -m "Hello!" --headless
```

### Command Line Options

```
-n, --number      Phone number with country code (e.g., +1234567890)
-m, --message     Message to send
--headless        Run browser in background (headless mode)
--no-confirm      Skip confirmation prompt
-h, --help        Show help message
```

## 📋 How It Works

1. **Browser Launch**: Opens Chrome browser with WhatsApp Web
2. **Login Check**: Detects if you need to scan QR code for login
3. **Number Processing**: Creates direct WhatsApp URL for the target number
4. **Chat Opening**: Navigates to chat with the specified number
5. **Message Sending**: Types and sends the message automatically

## 🔧 Configuration

### Environment Variables

Create a `.env` file to customize behavior:

```env
# Chrome Profile Path (optional)
CHROME_PROFILE_PATH=/path/to/your/chrome/profile
```

### Using Chrome Profile (Recommended)

To avoid scanning the QR code every time:

1. Find your Chrome profile path:
   - **macOS**: `~/Library/Application Support/Google/Chrome/Default`
   - **Windows**: `%LOCALAPPDATA%\Google\Chrome\User Data\Default`
   - **Linux**: `~/.config/google-chrome/Default`

2. Add the path to your `.env` file:

   ```env
   CHROME_PROFILE_PATH=/your/chrome/profile/path
   ```

## 📱 Phone Number Format

Always include the country code:

- ✅ Good: `+1234567890`
- ✅ Good: `+44 1234 567890`
- ❌ Bad: `1234567890`
- ❌ Bad: `(123) 456-7890`

## 🛡️ Security & Privacy

- 🔒 **No Data Storage**: This tool doesn't store your messages or contacts
- 🌐 **Local Only**: All automation happens locally on your machine
- 🔐 **Uses Your Session**: Leverages your existing WhatsApp Web login
- 📝 **Open Source**: All code is visible and auditable

## ⚠️ Important Notes

1. **WhatsApp Terms**: Use responsibly and comply with WhatsApp's Terms of Service
2. **Rate Limiting**: Don't send too many messages too quickly to avoid being blocked
3. **Login Required**: You need to scan QR code on first use (unless using Chrome profile)
4. **Internet Required**: Requires active internet connection
5. **Browser Dependency**: Requires Chrome browser to be installed

## 🔧 Troubleshooting

### Common Issues

1. **"Failed to login to WhatsApp Web"**
   - Make sure you scan the QR code within the time limit
   - Check your internet connection
   - Try using a Chrome profile path in `.env`

2. **"Failed to open chat with number"**
   - Verify phone number format (include country code)
   - Make sure the number is valid and has WhatsApp
   - Check if WhatsApp Web is working normally in regular browser

3. **"Failed to send message"**
   - Make sure you're logged into WhatsApp Web
   - Check if the chat opened successfully
   - Try sending a test message manually first

4. **Chrome driver issues**
   - The script automatically downloads the correct ChromeDriver
   - Make sure Chrome browser is installed and up to date

### Getting Help

If you encounter issues:

1. Check the colored console output for specific error messages
2. Try running in non-headless mode to see what's happening
3. Verify WhatsApp Web works normally in your browser
4. Make sure all dependencies are installed correctly

## 🎯 Example Use Cases

- **Customer Support**: Send automated responses or notifications
- **Marketing**: Send promotional messages (follow local regulations)
- **Personal**: Send reminders or notifications to family/friends
- **Business**: Order confirmations, appointment reminders
- **Development**: Testing chat bots or integrations

## 📄 License

This project is provided as-is for educational and automation purposes. Please use responsibly and in accordance with WhatsApp's Terms of Service.

## 🤝 Contributing

Feel free to improve this project by:

- Reporting bugs
- Suggesting new features
- Submitting pull requests
- Improving documentation

---

**Happy Automating!** 🚀📱💬
