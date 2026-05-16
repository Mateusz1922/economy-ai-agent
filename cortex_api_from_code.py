import requests
import snowflake.connector

ACCOUNT   = "<your_account>"            # e.g. "myorg-myaccount"
HOST      = f"{ACCOUNT}.snowflakecomputing.com"
USER      = "<your_username>"
PASSWORD  = "<your_password>"
SEMANTIC_VIEW = "ECON_AGENT_DB.ANALYTICS.ECONOMIC_DASHBOARD_SEMANTIC"
WAREHOUSE = "COMPUTE_WH"
DATABASE  = "ECON_AGENT_DB"
SCHEMA    = "ANALYTICS"

# Step 1 — Get a session token for the REST API
login = requests.post(
    f"https://{HOST}/session/v1/login-request",
    json={"data": {"ACCOUNT_NAME": ACCOUNT, "LOGIN_NAME": USER, "PASSWORD": PASSWORD}},
    headers={"Content-Type": "application/json"},
)
token = login.json()["data"]["token"]

# Step 2 — Ask Cortex Analyst (REST API)
question = "What is the current unemployment rate?"
resp = requests.post(
    f"https://{HOST}/api/v2/cortex/analyst/message",
    json={
        "messages": [{"role": "user", "content": [{"type": "text", "text": question}]}],
        "semantic_view": SEMANTIC_VIEW,
    },
    headers={"Authorization": f'Snowflake Token="{token}"', "Content-Type": "application/json"},
)

# Step 3 — Parse the response
data = resp.json()
sql_statement = None
for block in data.get("message", {}).get("content", []):
    if block["type"] == "text":
        print("🧠 Analyst:", block["text"])
    elif block["type"] == "sql":
        sql_statement = block["statement"]
        print(f"\n📝 Generated SQL:\n{sql_statement}")

# Step 4 — Execute the SQL with the Python connector
if sql_statement:
    conn = snowflake.connector.connect(
        account=ACCOUNT, user=USER, password=PASSWORD,
        warehouse=WAREHOUSE, database=DATABASE, schema=SCHEMA,
    )
    cur = conn.cursor()
    cur.execute(sql_statement)
    cols = [desc[0] for desc in cur.description]
    rows = cur.fetchall()
    print(f"\n📊 Result:")
    print(" | ".join(cols))
    for row in rows:
        print(" | ".join(str(v) for v in row))
    cur.close()
    conn.close()