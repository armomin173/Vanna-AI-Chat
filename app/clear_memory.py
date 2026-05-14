import os
from pinecone import Pinecone
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def clear_pinecone_index():
    api_key = os.getenv("PINECONE_API_KEY")
    index_name = os.getenv("PINECONE_INDEX_NAME", "vanna-memory").strip()
    
    if not api_key:
        print("Error: PINECONE_API_KEY not found in .env file.")
        return

    print(f"Connecting to Pinecone index: '{index_name}'...")
    
    try:
        # Initialize Pinecone
        pc = Pinecone(api_key=api_key)
        
        # Connect to the index
        index = pc.Index(index_name)
        
        # Check if index has data
        stats = index.describe_index_stats()
        total_vectors = stats.get('total_vector_count', 0)
        
        if total_vectors == 0:
            print(f"Index '{index_name}' is already empty.")
            return

        print(f"Found {total_vectors} vectors. Deleting all data...")
        index.delete(delete_all=True)
        print(f"Successfully cleared all data from index '{index_name}'.")
        
    except Exception as e:
        print(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    clear_pinecone_index()
