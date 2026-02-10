# WhatsApp Automation

A powerful WhatsApp automation tool that sends images to multiple contacts via WhatsApp Web using Selenium automation.

## Features

- 🤖 **Automated Messaging**: Send images to multiple WhatsApp contacts automatically
- 🔐 **Session Persistence**: Login session is saved, so you don't need to scan QR code every time
- 📸 **Bulk Image Sending**: Send multiple images to each contact in one go
- 🖥️ **Web-Based**: Works with WhatsApp Web (no API keys needed)
- 🌐 **REST API**: FastAPI-based API for programmatic access
- 🎯 **HD Quality Support**: Optional HD quality for images

## Project Structure

```
whatsapp_automation/
├── whatsapp_automation.py    # Main bot class using Selenium
├── whatsapp_api.py           # FastAPI wrapper for REST access
├── README.md                  # This file
├── images/                   # Sample images folder
└── whatsapp_session/         # Chrome profile for session persistence
```

## Prerequisites

- **Python 3.8+**
- **Google Chrome** browser
- **ChromeDriver** (automatically managed by selenium)

### Python Dependencies

```bash
pip install selenium fastapi uvicorn python-multipart
```

## Installation

1. Clone or download this project:
```bash
git clone <repository-url>
cd whatsapp_automation
```

2. Install dependencies:
```bash
pip install selenium fastapi uvicorn python-multipart
```

3. (Optional) Ensure Chrome is installed on your system

## Usage

### Option 1: Direct Python Script

Edit `whatsapp_automation.py` and modify the contact list and folder path:

```python
# Define your contacts
contact_list = ["Contact Name 1", "Contact Name 2", "Group Name 1"]

# Path to images folder or single image
folder_path = "./images"
```

Then run:
```bash
python whatsapp_automation.py
```

The first time you run it, scan the QR code on WhatsApp Web. Subsequent runs will use the saved session.

### Option 2: REST API (FastAPI)

1. Start the API server:
```bash
uvicorn whatsapp_api:app --host 0.0.0.0 --port 8000
```

2. Send images via cURL:
```bash
curl -X POST "http://localhost:8000/send" \
  -F "contacts=Contact1,Contact2" \
  -F "folder_path=./images"
```

3. Or using HTTPie:
```bash
http POST http://localhost:8000/send \
  contacts="Contact1,Contact2" \
  folder_path="./images"
```

#### API Endpoint

**POST /send**

Send images to multiple WhatsApp contacts.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| contacts | string | Yes | Comma-separated list of contact names |
| folder_path | string | Yes | Path to images folder or single image file |
| message | string | No | Optional message text |

**Response:**
```json
{
  "status": "success",
  "message": "Messages sent successfully!",
  "contacts_processed": 2
}
```

## How It Works

1. **Session Initialization**: The bot uses Chrome with a user profile to persist your WhatsApp Web login session
2. **Contact Search**: Searches for each contact in your WhatsApp contact list
3. **Attachment Upload**: Clicks the attachment button and selects "Photos & Videos"
4. **Image Upload**: Uploads all images from the specified folder
5. **HD Quality**: Attempts to enable HD quality (falls back to normal if not available)
6. **Send**: Sends all images to the contact

## Configuration

### Customizing Contact List

In `whatsapp_automation.py`, modify:
```python
contact_list = [
    "John Doe",
    "Jane Smith",
    "Family Group",
    "Work Team"
]
```

### Customizing Image Folder

```python
folder_path = "./path/to/your/images"
# Or single file:
folder_path = "./path/to/image.jpg"
```

### Custom Chrome Profile

By default, the bot uses `./whatsapp_session` for session storage. To use a different profile:

```python
bot = WhatsAppBot(profile_path="/path/to/profile")
```

## Notes

- ✅ Works with individual contacts and groups
- ✅ Supports JPG, PNG, GIF, WebP images
- ✅ Session persists across restarts (no QR code needed after first login)
- ⚠️ Keep Chrome browser open while the script is running
- ⚠️ Some images may trigger quality downgrade if they exceed WhatsApp's limits
- ⚠️ Rate limiting may occur if sending too many messages quickly

## Troubleshooting

### Session Not Persisting
- Ensure `whatsapp_session` folder exists and is writable
- Don't delete or modify files in `whatsapp_session`

### Contact Not Found
- Verify the exact contact name as it appears in WhatsApp
- Check for typos or extra spaces

### Images Not Uploading
- Ensure images are in supported formats (JPG, PNG, GIF, WebP)
- Check that the folder path is correct
- Verify files are not corrupted

### Chrome Issues
- Update Chrome browser to latest version
- Try running with `--no-sandbox` flag (already enabled)

## Security Considerations

- 🔒 Session data is stored locally in `whatsapp_session`
- ⚠️ Keep your session folder private
- ⚠️ Don't share your session files
- ✅ No WhatsApp API keys required (uses official WhatsApp Web)

## License

MIT License - Feel free to use and modify as needed.

## Contributing

Contributions are welcome! Please feel free to submit issues and pull requests.

---

**Note**: This tool is for educational and personal use. Please respect WhatsApp's Terms of Service and avoid spam.

