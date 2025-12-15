import requests
from dotenv import load_dotenv
import os
import pandas as pd


# Load environment variables from .env file
load_dotenv()
GOOGLE_SHEET_API = os.getenv("GOOGLE_SHEET_API")
GOOGLE_SHEET_LINK = os.getenv("GOOGLE_SHEET_API_LINK","")

class DataManager:

    def __init__(self):
        self.user_data = requests.get(url=GOOGLE_SHEET_LINK)

    def get_user_data(self):
        self.sheet = self.user_data.json()["sheet1"]
        pd_data = pd.DataFrame(self.sheet)
        return pd_data  
    
    

    


