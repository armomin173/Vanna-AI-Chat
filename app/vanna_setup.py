import os
from dotenv import load_dotenv

# Standard Vanna Imports
from vanna import Agent
from vanna.core.registry import ToolRegistry
from vanna.core.user import UserResolver, User, RequestContext
from vanna.tools import RunSqlTool, VisualizeDataTool
from vanna.tools.agent_memory import SaveQuestionToolArgsTool, SearchSavedCorrectToolUsesTool, SaveTextMemoryTool
from vanna.integrations.openai import OpenAILlmService
from vanna.integrations.mysql import MySQLRunner
from vanna.integrations.pinecone.agent_memory import PineconeAgentMemory

load_dotenv(os.path.join(os.path.dirname(__file__), '.env'))

# --- Configuration Classes ---

class SimpleUserResolver(UserResolver):
    async def resolve_user(self, request_context: RequestContext) -> User:
        user_email = request_context.get_cookie('vanna_email') or 'guest@example.com'
        group = 'admin' if user_email == 'admin@example.com' else 'user'
        return User(id=user_email, email=user_email, group_memberships=[group])

# --- Agent Factory ---

def setup_vanna():
    # 1. Configure LLM
    llm = OpenAILlmService(
        model=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
        api_key=os.getenv("GROQ_API_KEY"),
        base_url=os.getenv("GROQ_BASE_URL", "https://api.groq.com/openai/v1")
    )

    # 2. Configure Database
    db_tool = RunSqlTool(
        sql_runner=MySQLRunner(
            host=os.getenv("MYSQL_HOST", "localhost"),
            database=os.getenv("MYSQL_DB", "zetheta_db"),
            user=os.getenv("MYSQL_USER", "root"),
            password=os.getenv("MYSQL_PASS", ""),
            port=int(os.getenv("MYSQL_PORT", 3306))
        )
    )

    # 3. Configure Agent Memory
    agent_memory = PineconeAgentMemory(
        api_key=os.getenv("PINECONE_API_KEY"),
        environment=os.getenv("PINECONE_ENVIRONMENT", "us-east-1"),
        index_name=os.getenv("PINECONE_INDEX_NAME", "vanna-memory")
    )

    # 4. Initialize Tools
    tools = ToolRegistry()
    tools.register_local_tool(db_tool, access_groups=['admin', 'user'])
    tools.register_local_tool(SaveQuestionToolArgsTool(), access_groups=['admin'])
    tools.register_local_tool(SearchSavedCorrectToolUsesTool(), access_groups=['admin', 'user'])
    tools.register_local_tool(SaveTextMemoryTool(), access_groups=['admin', 'user'])
    tools.register_local_tool(VisualizeDataTool(), access_groups=['admin', 'user'])

    # 5. Create Agent
    agent = Agent(
        llm_service=llm,
        tool_registry=tools,
        user_resolver=SimpleUserResolver(),
        agent_memory=agent_memory
    )
    
    return agent
