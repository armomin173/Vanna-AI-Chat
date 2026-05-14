from vanna_setup import setup_vanna
import os
from dotenv import load_dotenv

load_dotenv()

def train_vanna():
    vn = setup_vanna()
    
    # 1. Train on DDL (Schema)
    # This automatically fetches DDL for all tables in the connected database
    df_ddl = vn.run_sql("SHOW TABLES")
    table_names = df_ddl.iloc[:, 0].tolist()
    
    print(f"Found {len(table_names)} tables. Starting training...")
    
    for table in table_names:
        print(f"Training on table: {table}")
        try:
            ddl_df = vn.run_sql(f"SHOW CREATE TABLE {table}")
            ddl = ddl_df.iloc[0, 1]
            vn.train(ddl=ddl)
        except Exception as e:
            print(f"Could not train on {table}: {e}")

    # 2. Add documentation (Optional but recommended)
    # You can add business logic here
    # vn.train(documentation="The table zethea_2_wc_orders contains customer orders.")

    print("Training completed!")

if __name__ == "__main__":
    train_vanna()
