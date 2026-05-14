# ZeTheta: FinTech & Agentic AI Overview

ZeTheta Algorithms is a FinTech startup pioneering innovation in financial markets through **gamified simulations** and **Agentic AI**. This Vanna AI implementation serves as a core component of the ZeTheta ecosystem, enabling students and professionals to interact with complex financial data using natural language.

## 1. Core Mission
*   **WorkBridge Platform:** Connecting students with employers through project assessments.
*   **Invisible Financial Institution:** Preparing users for a future where Agentic AI transforms financial operations.
*   **Financial SLM:** Developing specialized Small Language Models for market participants.

## 2. Role of Vanna AI in ZeTheta
Vanna AI acts as the "Natural Language Interface" to the ZeTheta data lake, allowing users to:
1.  **Analyze Simulations:** Query performance data from gamified trading exercises.
2.  **Evaluate Projects:** Assess student work and transaction patterns.
3.  **Market Research:** Explore the registry of 60,000+ financial instruments.


---

## 2. How It Works (The RAG Architecture)

Vanna operates in two distinct phases:

### Phase A: The Training Phase (Building the Brain)
You provide Vanna with metadata about your database. Vanna converts this metadata into **embeddings** (mathematical representations of meaning) and stores them in a **Vector Database**.

You can train Vanna on:
*   **DDL (Data Definition Language):** Your `CREATE TABLE` statements.
*   **Documentation:** Plain text descriptions of your business logic (e.g., "The 'active' flag means the user has logged in within 30 days").
*   **SQL Examples:** Valid "Question + SQL" pairs. This is the most effective way to teach Vanna complex joins.

### Phase B: The Inference Phase (Asking Questions)
1. **User Input:** A user asks, "Who are the top 5 customers by revenue?"
2. **Context Retrieval:** Vanna searches the Vector DB for the most relevant DDL, documentation, and SQL examples.
3. **Prompt Construction:** Vanna sends the question + retrieved context to the LLM.
4. **SQL Generation:** The LLM returns a SQL query.
5. **Execution:** Vanna (optionally) runs the SQL against your database and returns the result.

---

## 3. Data Storage & Privacy

One of Vanna's strengths is its flexible storage model. It handles three types of data differently:

| Data Type | Description | Where is it stored? |
| :--- | :--- | :--- |
| **Metadata** | DDL, Docs, SQL Examples. | **Vector Database.** (Options: Vanna's hosted DB, ChromaDB, Marqo, Pinecone). |
| **Actual Data** | The rows in your tables. | **Stays in your Database.** Vanna generates the query; your application executes it locally. |
| **Credentials** | DB passwords, API keys. | **Your Environment.** Should be managed via `.env` files. |

---

## 4. Key Components

### The LLM (The Language Model)
Vanna is **LLM-agnostic**. You can use:
*   **Gemini** (via Google)
*   **OpenAI** (GPT-4/3.5)
*   **Anthropic** (Claude)
*   **Ollama** (for local models like Llama 3)

### The Vector Database (The Search Engine)
Vanna uses this to store the "knowledge" it gains during training.
*   **Vanna Cloud:** Easiest to start, zero setup.
*   **ChromaDB:** Popular open-source local option.
*   **Pinecone/Milvus:** For enterprise-scale vector storage.

---

## 5. Typical Workflow

1.  **Initialize:** Define which LLM and Vector DB you want to use.
2.  **Connect:** Provide connection strings for your SQL database (Postgres, Snowflake, etc.).
3.  **Train:** Run `vn.train(ddl="...")` or `vn.train(sql="...")`.
4.  **Query:** Use `vn.ask("How many users signed up last week?")`.
5.  **Deploy:** Wrap the logic in a **Streamlit** app or a **FastAPI** endpoint.

---

## 6. Pro-Tips for Accuracy
*   **Start with DDL:** Always train on your table schemas first.
*   **Use SQL Pairs:** If Vanna makes a mistake, give it the correct SQL and run `vn.train(question="...", sql="...")`. It will learn and won't repeat that mistake.
*   **Be Descriptive:** The better your column names and documentation, the better the AI performs.
