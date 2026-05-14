import os
from dotenv import load_dotenv

# All imports exactly from the official "Complete Code" example
from vanna import Agent
from vanna.core.registry import ToolRegistry
from vanna.core.user import UserResolver, User, RequestContext
from vanna.tools import RunSqlTool, VisualizeDataTool
from vanna.tools.agent_memory import SaveQuestionToolArgsTool, SearchSavedCorrectToolUsesTool, SaveTextMemoryTool
from vanna.servers.fastapi import VannaFastAPIServer
from vanna.integrations.google import GeminiLlmService
from vanna.integrations.mysql import MySQLRunner
from vanna.integrations.pinecone.agent_memory import PineconeAgentMemory

load_dotenv()

# --- Configuration Classes ---

# Configure user authentication (Exactly from the example)
class SimpleUserResolver(UserResolver):
    async def resolve_user(self, request_context: RequestContext) -> User:
        user_email = request_context.get_cookie('vanna_email') or 'guest@example.com'
        group = 'admin' if user_email == 'admin@example.com' else 'user'
        return User(id=user_email, email=user_email, group_memberships=[group])

# --- Agent Factory ---

def setup_vanna():
    # 1. Configure your LLM (Exactly from the example)
    llm = GeminiLlmService(
        model=os.getenv("GEMINI_MODEL", "gemini-2.5-pro"),
        api_key=os.getenv("GOOGLE_API_KEY")
    )

    # 2. Configure your database (Exactly from the example)
    db_tool = RunSqlTool(
        sql_runner=MySQLRunner(
            host=os.getenv("MYSQL_HOST", "localhost"),
            database=os.getenv("MYSQL_DB", "zetheta_db"),
            user=os.getenv("MYSQL_USER", "root"),
            password=os.getenv("MYSQL_PASS", ""),
            port=int(os.getenv("MYSQL_PORT", 3306))
        )
    )

    # 3. Configure your agent memory (Exactly from the example)
    agent_memory = PineconeAgentMemory(
        api_key=os.getenv("PINECONE_API_KEY"),
        environment=os.getenv("PINECONE_ENVIRONMENT", "us-east-1"),
        index_name=os.getenv("PINECONE_INDEX_NAME", "vanna-memory")
    )

    # 4. Initialize the user resolver
    user_resolver = SimpleUserResolver()

    # 5. Create your agent (Exactly from the example)
    tools = ToolRegistry()
    tools.register_local_tool(db_tool, access_groups=['admin', 'user'])
    tools.register_local_tool(SaveQuestionToolArgsTool(), access_groups=['admin'])
    tools.register_local_tool(SearchSavedCorrectToolUsesTool(), access_groups=['admin', 'user'])
    tools.register_local_tool(SaveTextMemoryTool(), access_groups=['admin', 'user'])
    tools.register_local_tool(VisualizeDataTool(), access_groups=['admin', 'user'])

    agent = Agent(
        llm_service=llm,
        tool_registry=tools,
        user_resolver=user_resolver,
        agent_memory=agent_memory
    )
    
    return agent
