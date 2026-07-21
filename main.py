import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# 1. Load variables from .env file
load_dotenv()

database_url = os.environ.get("DIRECT_URL")
if database_url:
    print('✅ Environment URL found successfully')
else:
    print('❌ URL not found in environment variables')
    exit(1) 

# 2. Initialize the pooled engine
engine = create_engine(database_url, pool_size=10, pool_pre_ping=True)

if __name__ == "__main__":
    
    with engine.connect() as con:
        # FIX: Single clean string with the correct schema spelling (play_out)
        query = text("SELECT * FROM test;")
        
        result = con.execute(query)
        
        # Safely extract and print data rows
        for row in result:
            print(row)
