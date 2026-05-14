import asyncio
import os
import uuid
from dotenv import load_dotenv
from vanna_setup import setup_vanna
from vanna.core.user import RequestContext
from vanna.core.tool import ToolContext
from vanna.capabilities.sql_runner import RunSqlToolArgs

load_dotenv()

async def run_training():
    print("🚀 Initializing Agent for Verified Training...")
    agent = setup_vanna()
    
    # Create ToolContext for training
    request_context = RequestContext(metadata={})
    user = await agent.user_resolver.resolve_user(request_context)
    context = ToolContext(
        user=user,
        conversation_id=str(uuid.uuid4()),
        request_id=str(uuid.uuid4()),
        agent_memory=agent.agent_memory
    )
    
    # Get the SQL Tool to fetch DDL
    sql_tool_wrapper = await agent.tool_registry.get_tool("run_sql")
    sql_tool = sql_tool_wrapper._wrapped_tool
    
    # 1. CORE DATASET TRAINING (DDL)
    # These are the tables verified in the deep dive
    target_tables = [
        'zethea_2_wc_customer_lookup',      # User Profiles
        'zethea_2_wallet_transaction',     # Financial Credits
        'zethea_2_wc_orders',              # Enrollment Header
        'zethea_2_woocommerce_order_items', # Enrollment Details
        'zethea_2_script_master',          # Financial Instruments
        'zethea_2_scrip_transaction'       # Simulation Activity
    ]
    
    print(f"📊 Loading DDL for {len(target_tables)} core tables...")
    for table in target_tables:
        try:
            args = RunSqlToolArgs(sql=f"SHOW CREATE TABLE {table}")
            ddl_df = await sql_tool.sql_runner.run_sql(args=args, context=context)
            ddl = ddl_df.iloc[0, 1]
            
            await agent.agent_memory.save_text_memory(
                content=f"Table Schema for {table}:\n{ddl}", 
                context=context
            )
            print(f"✅ Loaded: {table}")
        except Exception as e:
            print(f"❌ Error loading {table}: {str(e)}")

    # 2. BUSINESS LOGIC (THE BLUEPRINT)
    print("🧠 Teaching Verified Business Rules...")
    rules = [
        "ZeTheta is a FinTech platform for project-based learning and trading simulations.",
        "To get a student's name, ALWAYS JOIN zethea_2_wc_customer_lookup on user_id. DO NOT search for a 'users' table.",
        "The 'username' and 'first_name' columns in 'zethea_2_wc_customer_lookup' contain student identities.",
        "A user's simulation credit balance is found in 'zethea_2_wallet_transaction.balance'.",
        "A 'cr' type in wallet_transaction means Credit, and 'dr' means Debit.",
        "To find what project a student enrolled in, join zethea_2_wc_orders with zethea_2_woocommerce_order_items using order_id.",
        "Simulated stock trades are in 'zethea_2_scrip_transaction' and link to 'zethea_2_script_master' via 'scrip_id = scripcode'."
    ]
    
    for rule in rules:
        await agent.agent_memory.save_text_memory(content=rule, context=context)

    # 3. GOLDEN SQL PAIRS (VERIFIED PATHS)
    print("⭐ Training on Golden SQL Pairs...")
    
    gold_pairs = [
        {
            "q": "Who are the most active traders (top 5 by name)?",
            "sql": "SELECT c.first_name, c.username, COUNT(t.transaction_id) as trade_count FROM zethea_2_wc_customer_lookup c JOIN zethea_2_scrip_transaction t ON c.user_id = t.user_id GROUP BY c.first_name, c.username ORDER BY trade_count DESC LIMIT 5"
        },
        {
            "q": "What is the total simulation balance across all users?",
            "sql": "SELECT SUM(balance) FROM zethea_2_wallet_transaction WHERE transaction_id IN (SELECT MAX(transaction_id) FROM zethea_2_wallet_transaction GROUP BY user_id)"
        },
        {
            "q": "Which students have the largest simulation wallets?",
            "sql": "SELECT c.first_name, w.balance FROM zethea_2_wc_customer_lookup c JOIN zethea_2_wallet_transaction w ON c.user_id = w.user_id WHERE w.transaction_id IN (SELECT MAX(transaction_id) FROM zethea_2_wallet_transaction GROUP BY user_id) ORDER BY w.balance DESC LIMIT 10"
        },
        {
            "q": "List the last 5 project enrollments with student names.",
            "sql": "SELECT c.first_name, i.order_item_name as project_name, o.date_created_gmt FROM zethea_2_wc_customer_lookup c JOIN zethea_2_wc_orders o ON c.customer_id = o.customer_id JOIN zethea_2_woocommerce_order_items i ON o.id = i.order_id ORDER BY o.date_created_gmt DESC LIMIT 5"
        }
    ]

    for pair in gold_pairs:
        await agent.agent_memory.save_tool_usage(
            question=pair["q"],
            tool_name="run_sql",
            args={"sql": pair["sql"]},
            context=context,
            success=True
        )

    print("✨ Training Complete! The Agent is now using the Verified Database Blueprint.")

if __name__ == "__main__":
    asyncio.run(run_training())
