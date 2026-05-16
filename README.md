# 📊 Ask the US Economy — Conversational AI Agent

An end-to-end LLM-powered data application that allows users to ask plain-English questions about the US economy (Inflation/CPI, Unemployment Rate, and Mortgage Rates). 

The project showcases a hybrid cloud architecture combining **Snowflake's modern data platform** with an **external OpenAI API engine** using advanced network security configurations.

---

## 🏗️ Architecture & Data Pipeline

The application bypasses traditional heavy ETL pipelines and leverages a modern, declarative, and cost-optimized stack:

1. **Data Ingestion (Zero ETL):** Subscribed to free public financial datasets directly via the **Snowflake Marketplace**.
2. **Prototyping (Snowpark):** Built and tested data transformation logic (filtering, combining, pivoting) using the **Snowpark Python API**.
3. **Production Pipeline (Dynamic Tables):** Implemented automated, incremental data refreshes using Snowflake **Dynamic Tables** (configured with a `1-hour` target lag), eliminating the need for external orchestrators like Airflow or dbt.
4. **Network Integration (EAI):** Established a secure outbound connection from Snowflake to the OpenAI API using **Network Rules** and **External Access Integrations (EAI)** to maintain enterprise-grade security.
5. **User Interface (Streamlit):** Developed a native web interface deployed directly inside Snowflake using **Streamlit in Snowflake (Serverless Runtime)**.

---

## 🛠️ Project Structure

```text
├── .streamlit/
│   └── config.toml          # Streamlit theme and settings
├── streamlit_app.py         # Main Streamlit application code
├── snowflake.yml            # Snowflake CLI project definition file
├── economy-agent.ipynb      # Snowpark prototyping notebook
└── .gitignore               # Safe-guards for API secrets