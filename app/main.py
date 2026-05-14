from vanna_setup import setup_vanna
from vanna.servers.fastapi import VannaFastAPIServer

# Initialize the agent exactly as configured in setup_vanna (per docs)
agent = setup_vanna()

# Run the server with FastAPI (Exactly from the "Complete Code" example)
server = VannaFastAPIServer(agent)

if __name__ == "__main__":
    # Access at http://localhost:8000
    server.run()
