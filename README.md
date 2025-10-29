An AI-powered PostgreSQL assistant built with Smolagents
 that can:

Connect to your database directly

Understand and describe its schema

Execute custom SQL queries

Return results in a clean, human-readable format

🚀 Features

✅ Connects securely to PostgreSQL databases
✅ Retrieves and explains schema (tables, columns, datatypes)
✅ Executes raw SQL queries (e.g., “get last 100 users”)
✅ Displays tabulated query results
✅ Uses Smolagents’ @tool system for safe code execution
✅ Easily extensible (e.g. vector DB memory, natural language querying)

🧩 Example Use Case

You can ask the agent things like:

Connect to my PostgreSQL database and describe all tables.

Then query the last 100 users from the “user” table.

The agent will:

Connect to your DB

Retrieve and summarize the schema

Run the SQL query

Return results as a table