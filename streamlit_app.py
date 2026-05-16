import streamlit as st
from snowflake.snowpark.context import get_active_session
from openai import OpenAI

session = get_active_session()

st.title("📊 Ask the US Economy")
st.caption("Powered by Snowflake Dynamic Tables & External OpenAI API")

# Ingesting data from Dynamic Table
@st.cache_data(ttl=600)
def load_data():
    return session.sql(
        "SELECT * FROM ECONOMIC_DASHBOARD_LIVE ORDER BY DATE DESC LIMIT 24"
    ).to_pandas()

data = load_data()

# chat interface initialization
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask about unemployment, inflation, or mortgage rates..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking (Connecting to OpenAI)..."):
            
            # prompt with data
            llm_prompt = f"""You are a US economic data analyst. Answer using ONLY this data.
Be concise. Cite specific numbers and dates.

DATA:
{data.to_string(index=False)}

QUESTION: {prompt}"""

            # --- API CONNECTION ---
            # OpenAI client initialization. Key got safely from st.secrets
            client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
            
            # run external model (e.g. gpt-4o-mini)
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": llm_prompt}],
                temperature=0.2
            )
            
            # get clear text from response
            answer = response.choices[0].message.content
            # ---------------------------------

            st.markdown(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})

with st.expander("📋 View raw data"):
    st.dataframe(data, use_container_width=True)