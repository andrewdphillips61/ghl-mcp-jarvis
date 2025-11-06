# How to Interact with the MCP Client

This guide shows you how to interact with your MCP client once it's running.

## Step 1: Start the Server

First, make sure you're in the project directory and start the FastAPI server:

```bash
cd /Users/andrewphillips/Desktop/mcp-client-python-master/api
uv run uvicorn main:app --reload
```

The server will start on `http://127.0.0.1:8000`

## Step 2: Interact with the API

You have several ways to interact with the MCP client:

### Option A: Interactive API Documentation (Easiest)

Open your browser and go to:
```
http://localhost:8000/docs
```

This provides a Swagger UI where you can:
- See all available endpoints
- Test endpoints directly
- View request/response schemas
- Try out queries and tool calls

### Option B: Command Line (cURL)

#### 1. Check Health Status
```bash
curl http://localhost:8000/health
```

Expected response:
```json
{
  "status": "healthy",
  "mcp_connected": true,
  "tools_available": <number>
}
```

#### 2. List Available Tools
```bash
curl http://localhost:8000/tools
```

This shows all MCP tools available from your server.

#### 3. Query with LLM (Natural Language)
```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query": "What tools are available?"}'
```

Or ask it to use tools:
```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query": "Get all contacts"}'
```

#### 4. Call a Tool Directly
```bash
curl -X POST http://localhost:8000/tools/call \
  -H "Content-Type: application/json" \
  -d '{
    "name": "<tool_name_from_tools_endpoint>",
    "args": {
      "param1": "value1",
      "param2": "value2"
    }
  }'
```

### Option C: Python Script

Create a Python script to interact with the API:

```python
import requests

BASE_URL = "http://localhost:8000"

# Check health
response = requests.get(f"{BASE_URL}/health")
print("Health:", response.json())

# List tools
response = requests.get(f"{BASE_URL}/tools")
tools = response.json()
print("\nAvailable tools:")
for tool in tools["tools"]:
    print(f"  - {tool['name']}: {tool['description']}")

# Query with LLM
response = requests.post(
    f"{BASE_URL}/query",
    json={"query": "What tools are available?"}
)
print("\nQuery response:", response.json())

# Call a tool directly
response = requests.post(
    f"{BASE_URL}/tools/call",
    json={
        "name": "mcp_JobMachineSubaccount_contacts_get-contacts",
        "args": {
            "query_locationId": "your_location_id",
            "query_limit": 10
        }
    }
)
print("\nTool result:", response.json())
```

### Option D: JavaScript/Node.js

```javascript
const BASE_URL = 'http://localhost:8000';

// Check health
fetch(`${BASE_URL}/health`)
  .then(res => res.json())
  .then(data => console.log('Health:', data));

// List tools
fetch(`${BASE_URL}/tools`)
  .then(res => res.json())
  .then(data => {
    console.log('Available tools:');
    data.tools.forEach(tool => {
      console.log(`  - ${tool.name}: ${tool.description}`);
    });
  });

// Query with LLM
fetch(`${BASE_URL}/query`, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ query: 'What tools are available?' })
})
  .then(res => res.json())
  .then(data => console.log('Query response:', data));

// Call a tool directly
fetch(`${BASE_URL}/tools/call`, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    name: 'tool_name',
    args: { param1: 'value1' }
  })
})
  .then(res => res.json())
  .then(data => console.log('Tool result:', data));
```

## Common Workflows

### Workflow 1: Discover Available Tools
```bash
# 1. Check connection
curl http://localhost:8000/health

# 2. List all tools
curl http://localhost:8000/tools

# 3. Ask the LLM about tools
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query": "What can I do with these tools? Give me examples."}'
```

### Workflow 2: Use Tools via Natural Language
```bash
# Ask in natural language, the LLM will figure out which tools to use
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query": "Get me the first 5 contacts"}'
```

### Workflow 3: Direct Tool Call
```bash
# First, get the tool name from /tools endpoint
# Then call it directly with specific parameters
curl -X POST http://localhost:8000/tools/call \
  -H "Content-Type: application/json" \
  -d '{
    "name": "mcp_JobMachineSubaccount_contacts_get-contacts",
    "args": {
      "query_locationId": "your_location_id",
      "query_limit": 5
    }
  }'
```

## Understanding the Responses

### Query Response Structure
When you use `/query`, the response contains a conversation:
```json
{
  "messages": [
    {
      "role": "user",
      "content": "your query"
    },
    {
      "role": "assistant",
      "content": "response from LLM"
    }
  ]
}
```

### Tool Call Response Structure
When you call a tool directly:
```json
{
  "result": [
    {
      "type": "text",
      "text": "tool result content"
    }
  ]
}
```

## Troubleshooting

### Server won't start
- Check if port 8000 is already in use: `lsof -i :8000`
- Make sure dependencies are installed: `uv sync`
- Check `.env` file is configured correctly

### "Failed to connect to MCP server"
- Verify `SERVER_SCRIPT_PATH` in `.env` points to a valid MCP server
- Check that the MCP server script is executable
- Review logs in `api/mcp_client.log`

### "No tools available"
- Ensure your MCP server is properly configured
- Check the health endpoint to see connection status
- Verify the MCP server exposes tools correctly

## Next Steps

1. **Start the server** (if not already running)
2. **Visit** http://localhost:8000/docs for interactive exploration
3. **Try a query** using natural language
4. **Explore available tools** via the `/tools` endpoint
5. **Call tools directly** if you know what you need

The API documentation at `/docs` is the best place to start exploring!



