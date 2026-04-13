from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time
import re
from typing import List, Tuple

class WhatsAppScraper:
    def __init__(self):
        self.driver = None
        self.chat_names = []
    
    def initialize(self):
        """Initialize Chrome driver for WhatsApp Web"""
        chrome_options = Options()
        # Uncomment for headless mode (no UI)
        # chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        self.driver.get("https://web.whatsapp.com/")
        
        # Wait for user to scan QR code
        print("Please scan the QR code to log in to WhatsApp Web...")
        time.sleep(30)  # Give user 30 seconds to scan
    
    def open_chat(self, chat_name: str) -> bool:
        """Open a specific chat by name"""
        try:
            # Search for chat
            search_box = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, '//input[@title="Search"]'))
            )
            search_box.clear()
            search_box.send_keys(chat_name)
            time.sleep(2)
            
            # Click first result
            chat_item = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, f'//div[@title="{chat_name}"]'))
            )
            chat_item.click()
            time.sleep(2)
            return True
        except Exception as e:
            print(f"Error opening chat {chat_name}: {e}")
            return False
    
    def extract_messages(self) -> List[str]:
        """Extract all messages from currently open chat"""
        try:
            messages = []
            message_elements = self.driver.find_elements(By.XPATH, '//div[@data-testid="msg-container"]')
            
            for element in message_elements:
                try:
                    text = element.text
                    if text:
                        messages.append(text)
                except:
                    continue
            
            return messages
        except Exception as e:
            print(f"Error extracting messages: {e}")
            return []
    
    def extract_job_links_from_messages(self, messages: List[str]) -> List[Tuple[str, str]]:
        """Extract job links and context from messages"""
        # Common job board URLs
        job_patterns = [
            r'(https?://(?:www\.)?(?:linkedin\.com|indeed\.com|glassdoor\.com|monster\.com|dice\.com|toptal\.com|upwork\.com|guru\.com)[^\s]*)',
            r'(https?://[^\s]*job[^\s]*)',
            r'(https?://\S+(?:career|position|apply)\S*)'
        ]
        
        jobs_found = []
        for message in messages:
            for pattern in job_patterns:
                matches = re.findall(pattern, message, re.IGNORECASE)
                for match in matches:
                    # Clean up URL
                    url = match[0] if isinstance(match, tuple) else match
                    jobs_found.append((url, message[:200]))  # Include message context
        
        return jobs_found
    
    def scrape_two_chats(self, chat_name_1: str, chat_name_2: str) -> dict:
        """Scrape both WhatsApp chats for job links"""
        if not self.driver:
            self.initialize()
        
        results = {
            chat_name_1: {"messages": [], "job_links": []},
            chat_name_2: {"messages": [], "job_links": []}
        }
        
        # Scrape first chat
        if self.open_chat(chat_name_1):
            messages = self.extract_messages()
            results[chat_name_1]["messages"] = messages
            results[chat_name_1]["job_links"] = self.extract_job_links_from_messages(messages)
            print(f"Found {len(results[chat_name_1]['job_links'])} job links in {chat_name_1}")
        
        # Scrape second chat
        if self.open_chat(chat_name_2):
            messages = self.extract_messages()
            results[chat_name_2]["messages"] = messages
            results[chat_name_2]["job_links"] = self.extract_job_links_from_messages(messages)
            print(f"Found {len(results[chat_name_2]['job_links'])} job links in {chat_name_2}")
        
        return results
    
    def close(self):
        """Close the browser"""
        if self.driver:
            self.driver.quit()
