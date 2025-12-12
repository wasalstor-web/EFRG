import os
from dotenv import load_dotenv
from supabase import create_client, Client

load_dotenv()

url: str = os.environ.get("SUPABASE_URL")
key: str = os.environ.get("SUPABASE_KEY")

if not url or not key:
    print("Error: SUPABASE_URL and SUPABASE_KEY must be set in .env file")
    exit(1)

supabase: Client = create_client(url, key)

print("Connected to Supabase (Python)!")

# Try to insert a new task
try:
    response = supabase.table('todos').insert({"task": "Hello from Python!"}).execute()
    print("Inserted data:", response.data)
except Exception as e:
    print("\n[!] Could not insert data. Make sure the 'todos' table exists.")
    print(f"Error details: {e}")

# Try to fetch data
try:
    response = supabase.table('todos').select("*").execute()
    print("Current Todos:", response.data)
except Exception as e:
    print("\n[!] Could not read data.")

