# Vanna AI System Architecture

This document outlines the architecture for the Vanna AI-powered Natural Language to SQL interface.

## 1. Project Overview
A web-based dashboard that allows users to query a PostgreSQL database using plain English.

*   **LLM:** Google Gemini (1.5 Pro/Flash)
*   **Vector DB:** ChromaDB (Local Metadata storage)
*   **Source DB:** MySQL (Local XAMPP Server)
*   **Interface:** Streamlit (UI & Server)

## 2. Directory Structure
All project code resides within the `app/` directory to maintain a clean workspace.

```text
/app
├── .env                # Secrets (API Keys, DB Credentials)
├── main.py             # Entry point (Streamlit App)
├── vanna_setup.py      # Vanna initialization & configuration
├── train.py            # Script to train Vanna on the schema
├── requirements.txt    # Python dependencies
└── utils/              # Helper functions
```

## 3. Data Flow

1.  **Input:** User enters a natural language question in the Streamlit UI.
2.  **Retrieval:** Vanna queries its **Local ChromaDB** to find relevant DDL and SQL examples.
3.  **Prompting:** Vanna sends the Question + Metadata to **Gemini**.
4.  **SQL Generation:** Gemini returns a SQL query.
5.  **Execution:** The app runs the SQL against the **MySQL** database.
6.  **Visualization:**
    *   Results are displayed in a table.
    *   Gemini generates Plotly code for a chart.
    *   Streamlit renders the chart.

## 4. Requirements

### Python Libraries
*   `vanna`: The core framework.
*   `streamlit`: The web interface.
*   `mysql-connector-python`: MySQL connector.
*   `google-generativeai`: For Gemini integration.
*   `python-dotenv`: To manage secrets.
*   `plotly`: For data visualization.
*   `pandas`: For data manipulation.

### External Credentials
*   `GOOGLE_API_KEY`: For Gemini.
*   `MYSQL_HOST`, `MYSQL_DB`, `MYSQL_USER`, `MYSQL_PASS`, `MYSQL_PORT`: For the MySQL connection.

## 5. Implementation Roadmap

1.  **Environment Setup:** Create the `app/` directory and install dependencies.
2.  **Configuration:** Set up the `vanna_setup.py` to initialize the LLM and Vector DB.
3.  **Training:** Create a script to feed the PostgreSQL schema (once available) into Vanna.
4.  **UI Development:** Build the Streamlit interface in `main.py`.
5.  **Testing:** Run the app and verify the Text-to-SQL flow.
