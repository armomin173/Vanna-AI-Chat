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
    print("🚀 Initializing Agent for DEEP Training (Advanced Logic & Edge Cases)...")
    agent = setup_vanna()
    
    # Create ToolContext
    request_context = RequestContext(metadata={})
    user = await agent.user_resolver.resolve_user(request_context)
    context = ToolContext(
        user=user,
        conversation_id=str(uuid.uuid4()),
        request_id=str(uuid.uuid4()),
        agent_memory=agent.agent_memory
    )
    
    # 1. CORE DATASET TRAINING (DDL)
    target_tables = [
        'zethea_2_wc_customer_lookup',      # User Profiles & Location
        'zethea_2_wallet_transaction',     # Wallet & Credits
        'zethea_2_wc_orders',              # Order Headers & Status
        'zethea_2_woocommerce_order_items', # Order Lines (Project Names)
        'zethea_2_script_master',          # Stock/Instrument Master
        'zethea_2_scrip_transaction'       # Trading Activity
    ]
    
    sql_tool_wrapper = await agent.tool_registry.get_tool("run_sql")
    sql_tool = sql_tool_wrapper._wrapped_tool

    print(f"📊 Refreshing DDL context for {len(target_tables)} tables...")
    for table in target_tables:
        try:
            args = RunSqlToolArgs(sql=f"SHOW CREATE TABLE {table}")
            ddl_df = await sql_tool.sql_runner.run_sql(args=args, context=context)
            ddl = ddl_df.iloc[0, 1]
            await agent.agent_memory.save_text_memory(content=f"Schema for {table}:\n{ddl}", context=context)
        except Exception as e:
            print(f"⚠️ DDL Error ({table}): {e}")

    # 2. ADVANCED BUSINESS RULES (HANDLING EDGE CASES)
    print("🧠 Teaching Expert Business Rules & Edge Cases...")
    rules = [
        # Enrollment Logic
        "A valid enrollment is an order in 'zethea_2_wc_orders'.",
        "The TOTAL REVENUE/AMOUNT for an order is stored in 'zethea_2_wc_orders.total_amount'. DO NOT use 'recurring_total' or 'order_item_total'.",
        "To filter for successful payments, use 'zethea_2_wc_orders.status = 'wc-completed''.",
        "To find the ACTUAL NAME of a course or project, look in 'zethea_2_woocommerce_order_items.order_item_name'.",
        "The join path for enrollments is: wc_customer_lookup.customer_id = wc_orders.customer_id -> wc_orders.id = woocommerce_order_items.order_id.",
        
        # Financial Logic
        "Simulation wallet transactions are in 'zethea_2_wallet_transaction'. Use 'type' = 'cr' for Credits and 'dr' for Debits.",
        "The current wallet balance for a user is found in the 'balance' column of their MOST RECENT transaction (highest transaction_id).",
        "A remark of 'Add Balance(Project Enrollment)' indicates a credit given for joining a course.",
        
        # Trading Logic
        "Trading simulations use 'zethea_2_scrip_transaction'. 'scrip_id' in this table links to 'scripcode' in 'zethea_2_script_master'.",
        "To find the total value of a trade, use the 'total' column in 'scrip_transaction'.",
        "The 'industry' and 'house' columns in 'script_master' are used to categorize companies (e.g., 'Tata', 'PSU', 'IT').",
        
        # Date Logic
        "For order dates, use 'zethea_2_wc_orders.date_created_gmt'.",
        "For wallet transaction dates, use 'zethea_2_wallet_transaction.date' (stored as a unix/bigint timestamp).",
        "For trading dates, use 'zethea_2_scrip_transaction.creation_time' (stored as unix/bigint timestamp)."
    ]
    
    for rule in rules:
        await agent.agent_memory.save_text_memory(content=rule, context=context)

    # 3. GOLDEN SQL PAIRS (EXPERT LEVEL)
    print("⭐ Training on Expert Golden SQL Pairs...")
    gold_pairs = [
        {
            "q": "What is the total revenue from completed enrollments?",
            "sql": "SELECT SUM(total_amount) FROM zethea_2_wc_orders WHERE status = 'wc-completed'"
        },
        {
            "q": "Who are the top 5 students by wallet balance?",
            "sql": "SELECT c.first_name, w.balance FROM zethea_2_wc_customer_lookup c JOIN zethea_2_wallet_transaction w ON c.user_id = w.user_id WHERE w.transaction_id IN (SELECT MAX(transaction_id) FROM zethea_2_wallet_transaction GROUP BY user_id) ORDER BY w.balance DESC LIMIT 5"
        },
        {
            "q": "Identify the most popular projects (completed orders only).",
            "sql": "SELECT i.order_item_name, COUNT(o.id) as enrollment_count FROM zethea_2_wc_orders o JOIN zethea_2_woocommerce_order_items i ON o.id = i.order_id WHERE o.status = 'wc-completed' AND i.order_item_type = 'line_item' GROUP BY i.order_item_name ORDER BY enrollment_count DESC LIMIT 10"
        },
        {
            "q": "Which industries are most traded in the simulation?",
            "sql": "SELECT m.industry, COUNT(t.transaction_id) as trade_count FROM zethea_2_scrip_transaction t JOIN zethea_2_script_master m ON t.scrip_id = m.scripcode GROUP BY m.industry ORDER BY trade_count DESC LIMIT 5"
        },
        {
            "q": "Show me the last 10 wallet transactions for user 'admin' with remarks.",
            "sql": "SELECT w.amount, w.type, w.balance, w.remark, FROM_UNIXTIME(w.date) as date FROM zethea_2_wallet_transaction w JOIN zethea_2_wc_customer_lookup c ON w.user_id = c.user_id WHERE c.username = 'admin' ORDER BY w.transaction_id DESC LIMIT 10"
        },
        {
            "q": "How many students joined from each city?",
            "sql": "SELECT city, COUNT(*) as student_count FROM zethea_2_wc_customer_lookup GROUP BY city ORDER BY student_count DESC"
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

    print("✨ Expert Training Complete! The Agent is now fully aware of Database edge cases.")

if __name__ == "__main__":
    asyncio.run(run_training())
