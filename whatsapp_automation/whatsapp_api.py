from fastapi import FastAPI, Form
from whatsapp_automation import WhatsAppBot

# Create FastAPI app
app = FastAPI()

# Global bot instance
bot = None

@app.post("/send")
async def send_messages(
    contacts: str = Form(...),
    folder_path: str = Form(...),
    message: str = Form(None)
):
    """Send images to contacts"""
    global bot
    
    # Split contacts by comma
    contact_list = [name.strip() for name in contacts.split(",")]
    
    # Initialize bot if not exists
    if bot is None:
        bot = WhatsAppBot()
        bot.open_whatsapp()
    
    # Send to all contacts
    bot.process_all_contacts(contact_list, folder_path)
    
    return {
        "status": "success",
        "message": "Messages sent successfully!",
        "contacts_processed": len(contact_list)
    }