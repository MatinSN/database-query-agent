from smolagents import tool
import psycopg2
from smolagents import CodeAgent, InferenceClientModel
from tabulate import tabulate
from smolagents import LiteLLMModel,MLXModel,OpenAIServerModel


@tool
def describe_database_schema(host: str, port: int, dbname: str, user: str, password: str) -> str:
    """
    Connects to a PostgreSQL database and retrieves a readable description of its schema.

    Args:
        host: Database host.
        port: Database port.
        dbname: Database name.
        user: Database username.
        password: Database password.
    """
    conn = psycopg2.connect(host=host, port=port, dbname=dbname, user=user, password=password)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT table_name, column_name, data_type
        FROM information_schema.columns
        WHERE table_schema = 'public'
        ORDER BY table_name, ordinal_position;
    """)
    schema_info = cursor.fetchall()
    conn.close()

    explanation = []
    for table, column, dtype in schema_info:
        explanation.append(f"Table `{table}` has column `{column}` of type `{dtype}`.")


@tool
def run_sql_query(host: str, port: int, dbname: str, user: str, password: str, query: str) -> str:
    """
    Executes a SQL query on a PostgreSQL database and returns the formatted results.

    Args:
        host: Database host.
        port: Database port.
        dbname: Database name.
        user: Database username.
        password: Database password.
        query: SQL query to execute.
    """
    conn = psycopg2.connect(host=host, port=port, dbname=dbname, user=user, password=password)
    cursor = conn.cursor()
    cursor.execute(query)
    rows = cursor.fetchall()
    columns = [desc[0] for desc in cursor.description]
    conn.close()

    if not rows:
        return "Query executed successfully, but no rows were returned."
    
    return tabulate(rows, headers=columns, tablefmt="grid")



# model = LiteLLMModel(
#     "openrouter/alibaba/tongyi-deepresearch-30b-a3b:free",
#     temperature=0.7,
#     max_tokens=4096,
#     api_base="https://openrouter.ai/api/v1",
#     api_key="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"
# )

model = OpenAIServerModel(
    model_id="openai/gpt-oss-20b:free",
    api_base="https://openrouter.ai/api/v1",
    api_key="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"
)
agent = CodeAgent(
    tools=[describe_database_schema,run_sql_query],
    model=model
)

agent.run("""
Connect to this database:
host=188.121.116.209
port=5439
dbname=paresh_api
user=paresh
password=entesharateparesh99

Can you name me the columns for auth_user?
""",max_steps=6)
