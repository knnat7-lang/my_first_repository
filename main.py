import os
from dotenv import load_dotenv

# 1. Load settings from the .env file
load_dotenv()

# 2. Get the application name
app_name = os.getenv("APP_NAME")

# 3. Get the secret API key
api_key = os.getenv("API_KEY")

# 4. Check required environment variables
if not app_name:
    print("Error: APP_NAME is missing!")
    exit()

if not api_key:
    print("Error: API_KEY is missing!")
    exit()

# 5. Display the results
print(f"Application name: {app_name}")
print(f"API_KEY loaded: {bool(api_key)}")