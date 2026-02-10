# Import required libraries
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import os
import time

#folder path and list of contacts 
contact_list = []
folder_path = ""


class WhatsAppBot: 
    def __init__(self, profile_path="./whatsapp_session"):
        # Save profile path
        self.profile_path = os.path.abspath(profile_path)
        
        # Setup Chrome options for session persistence
        chrome_options = Options()
        chrome_options.add_argument(f"user-data-dir={self.profile_path}")  # Save login session
        chrome_options.add_argument("--no-sandbox")  # Security setting
        chrome_options.add_argument("--disable-dev-shm-usage")  # Performance setting
        
        # Create Chrome driver with options
        self.driver = webdriver.Chrome(options=chrome_options)
        self.wait = WebDriverWait(self.driver, 60)
        
    def open_whatsapp(self):
        self.driver.get("https://web.whatsapp.com")
        self.driver.maximize_window()
        self.wait.until(
            EC.presence_of_element_located((By.XPATH, '//div[@aria-label="Search input textbox"]'))
        )
    def process_all_contacts(self, contact_list, folder_path):
        
        for index, name in enumerate(contact_list, 1):
 
            #     # ============================================================
            #     # STEP 1: SEARCH FOR CONTACT
            #     # ============================================================
                
            #     # Find search box
                search_box = self.wait.until(
                    EC.element_to_be_clickable((By.XPATH, '//div[@aria-label="Search input textbox"]'))
                )
                # Click on search box
                search_box.click()
                # Type contact name
                search_box.send_keys(name)
            
                
                # ============================================================
                # STEP 2: CLICK ON CONTACT
                # ============================================================
                
                # Wait for contact to appear in search results
                contact = self.wait.until(
                    EC.element_to_be_clickable((By.XPATH, f'//span[@title="{name}"]'))
                )
                
                # Click on the contact
                contact.click()
          
                # ============================================================
                # STEP 3: CLICK ATTACHMENT BUTTON
                # ============================================================
                
                # Find and click attachment button (clip icon)
                attachment_btn = self.wait.until(
                    EC.element_to_be_clickable((By.XPATH, '//button[@aria-label="Attach" and @data-tab="10"]'))
                )
                attachment_btn.click()
          
                # ============================================================
                # STEP 4: CLICK PHOTOS & VIDEOS OPTION
                # ============================================================
                
                # Find and click "Photos & videos" option
                photos_btn = self.wait.until(
                    EC.element_to_be_clickable((By.XPATH, '//span[text()="Photos & videos"]'))
                )
                photos_btn.click()
                
                # ============================================================
                # STEP 5: GET ALL IMAGES FROM FOLDER
                # ============================================================
                
                # Check if folder_path is a file or folder
                if os.path.isfile(folder_path):
                    # Single file
                    image_files = [folder_path]
                else:
                    # Get all image files from folder
                    image_files = [
                        os.path.join(folder_path, f) 
                        for f in os.listdir(folder_path) 
                        if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.webp'))
                    ]
    
                if not image_files:
                    print(f"✗ No images found!")
                    continue
                
                print(f"✓ Found {len(image_files)} image(s)")
                
                # ============================================================
                # STEP 6: UPLOAD IMAGES
                # ============================================================
        
                file_input = self.wait.until(
                    EC.presence_of_element_located((By.XPATH, '//input[@accept="image/*,video/mp4,video/3gpp,video/quicktime"]'))
                )
                
                # Send all image paths to input (upload multiple images at once)
                file_input.send_keys("\n".join(image_files))
                
                print(f"✓ {len(image_files)} image(s) uploaded")
                
                # ============================================================
                # STEP 7: ENABLE HD QUALITY (OPTIONAL)
                # ============================================================
                
                try:
                    # Try to find and click HD quality button (wait max 5 seconds)
                    hd_btn = WebDriverWait(self.driver, 5).until(
                        EC.element_to_be_clickable((By.XPATH, '//button[@aria-label="Photo quality"]'))
                    )
                    hd_btn.click()
                    
                    # Try to select HD quality option
                    hd_option = WebDriverWait(self.driver, 5).until(
                        EC.element_to_be_clickable((By.XPATH, '//span[contains(text(),"HD quality")]'))
                    )
                    hd_option.click()
                    
                    print(f"✓ HD quality enabled for {name}")
                    
                except:
                    # If HD button not found or can't be clicked, skip and send anyway
                    print(f"⚠ HD not available for these images, sending in normal quality")



                # ============================================================
                # STEP 8: SEND IMAGES
                # ============================================================
                
                # Find and click Send button
                send_btn = self.wait.until(
                    EC.element_to_be_clickable((By.XPATH, '//div[@role="button"][@aria-label="Send"]'))
                )
                send_btn.click()
                
                # ============================================================
                # STEP 9: CLEAR SEARCH BOX
                # ============================================================
             
                time.sleep(3)
            
                search_box = self.wait.until(
                    EC.element_to_be_clickable((By.XPATH, '//div[@aria-label="Search input textbox"]'))
                )
    
                # Click on search box
                search_box.click()
                # Clear the search box
                search_box.clear()
               
                try:
                    search_box = self.driver.find_element(By.XPATH, '//div[@aria-label="Search input textbox"]')
                    search_box.click()
                    search_box.clear()
                except:
                    pass
        
    def close(self):
        
        if self.driver:
            self.driver.quit()
            print("✓ Browser closed (session saved)")

# ============================================================
# MAIN EXECUTION
# ============================================================

if __name__ == "__main__":
    
    # Create bot instance (with session persistence)
    bot = WhatsAppBot(profile_path="./whatsapp_session")
    
    # Open WhatsApp Web
    bot.open_whatsapp()
    
    # Process all contacts and send images
    bot.process_all_contacts(contact_list, folder_path)
    
    # Wait for user input before closing
    input("\nPress Enter to close browser...")
    
    # Close browser
    bot.close()