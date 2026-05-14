import vanna
from vanna.google import GoogleGeminiChat
from vanna.chromadb import ChromaDB_VectorStore
import os
from dotenv import load_dotenv

load_dotenv()

class MyVanna(ChromaDB_VectorStore, GoogleGeminiChat):
    def __init__(self, config=None):
        ChromaDB_VectorStore.__init__(self, config=config)
        GoogleGeminiChat.__init__(self, config=config)

def setup_vanna():
    # Use Gemini from environment
    api_key = os.getenv("GOOGLE_API_KEY")
    model = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
    
    # Configuration for Vanna
    config = {
        'api_key': api_key,
        'model': model,
    }
    
    vn = MyVanna(config=config)
    
    # MySQL Connection
    vn.connect_to_mysql(
        host=os.getenv("MYSQL_HOST", "localhost"),
        dbname=os.getenv("MYSQL_DB", "zetheta_db"),
        user=os.getenv("MYSQL_USER", "root"),
        password=os.getenv("MYSQL_PASS", ""),
        port=int(os.getenv("MYSQL_PORT", 3306))
    )
    
    return vn
