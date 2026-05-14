import streamlit as st
from vanna_setup import setup_vanna
import pandas as pd

# Page Config
st.set_page_config(page_title="Vanna AI Data Chat", layout="wide")
st.title("💬 Vanna AI - Chat with your DB")

# Initialize Vanna
if "vn" not in st.session_state:
    st.session_state.vn = setup_vanna()

# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.header("Database Status")
    st.success(f"Connected to MySQL: {st.session_state.vn.run_sql('SELECT DATABASE()').iloc[0,0]}")
    st.info("System is ready for queries.")
    
    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.rerun()

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if "content" in message:
            st.markdown(message["content"])
        
        # Show technical details in an expander
        if "sql" in message:
            with st.expander("View Generated SQL & Explanation"):
                st.code(message["sql"], language="sql")
                if "explanation" in message:
                    st.markdown(f"**Explanation:** {message['explanation']}")
        
        if "df" in message:
            st.dataframe(message["df"])
        
        if "fig" in message:
            st.plotly_chart(message["fig"])

# Chat Input
if prompt := st.chat_input("Ask a question about your data"):
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate Response
    with st.chat_message("assistant"):
        with st.spinner("Analyzing data..."):
            history = [{"role": m["role"], "content": m["content"]} for m in st.session_state.messages[-5:]]
            
            try:
                # 1. Generate SQL
                sql = st.session_state.vn.generate_sql(prompt, chat_history=history)
                
                # 2. Generate SQL Explanation
                explanation = st.session_state.vn.generate_explanation(sql=sql)
                
                # 3. Run SQL
                df = st.session_state.vn.run_sql(sql)
                
                # 4. Generate Data Summary (The "Answer")
                summary = st.session_state.vn.generate_summary(question=prompt, df=df)
                st.markdown(summary)
                
                # 5. Technical Details in Expander
                with st.expander("View Generated SQL & Explanation"):
                    st.code(sql, language="sql")
                    st.markdown(f"**Explanation:** {explanation}")
                
                # 6. Show Data
                st.dataframe(df)
                
                # 7. Generate Visuals
                fig = None
                plotly_code = st.session_state.vn.generate_plotly_code(question=prompt, sql=sql, df=df)
                if plotly_code:
                    fig = st.session_state.vn.get_plotly_figure(plotly_code=plotly_code, df=df)
                    if fig:
                        st.plotly_chart(fig)
                
                # Save to history
                st.session_state.messages.append({
                    "role": "assistant", 
                    "content": summary,
                    "sql": sql,
                    "explanation": explanation,
                    "df": df,
                    "fig": fig
                })
                
            except Exception as e:
                error_msg = f"I encountered an error while processing your request: {str(e)}"
                st.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})
