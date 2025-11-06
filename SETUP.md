# Setup Guide for MCP Client

This guide will help you get the MCP client up and running so you can interact with MCP servers.

## Prerequisites

1. **Python 3.11 or higher** - Check with `python --version` or `python3 --version`
2. **uv package manager** (recommended) or pip
3. **An Anthropic API key** - Get one from [Anthropic Console](https://console.anthropic.com/)
4. **MCP Server** - Either:
   - A local Python/Node.js MCP server script, OR
   - Node.js and npm (if using GoHighLevel MCP server)

## Step-by-Step Setup

### 1. Install Dependencies

Using **uv** (recommended):
```bash
# Install uv if you don't have it
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install project dependencies
uv sync
```

Using **pip**:
```bash
# Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -e .
```

### 2. Configure Environment Variables

Create a `.env` file in the root directory:

```bash
cp .env.example .env
```

Then edit `.env` with your actual values:

**For a local MCP server:**
```env
ANTHROPIC_API_KEY=your_actual_anthropic_api_key
USE_GHL_SERVER=false
SERVER_SCRIPT_PATH=/absolute/path/to/your/mcp/server/script.py
```

**For GoHighLevel MCP server:**
```env
ANTHROPIC_API_KEY=your_actual_anthropic_api_key
USE_GHL_SERVER=true
GHL_PRIVATE_TOKEN=your_ghl_private_token
GHL_LOCATION_ID=your_ghl_location_id
```

### 3. Update Server Script Path (if using local server)

If you're using a local MCP server, make sure the path in `.env` points to your actual server script. The path should be absolute (start with `/` on Unix/Mac or `C:\` on Windows).

### 4. Start the Server

Navigate to the `api` directory and start the FastAPI server:

```bash
cd api
uvicorn main:app --reload
```

Or if using `uv`:
```bash
cd api
uv run uvicorn main:app --reload
```

The server will start on `http://127.0.0.1:8000`

### 5. Verify Setup

1. **Check health endpoint:**
   ```bash
   curl http://localhost:8000/health
   ```
   You should see:
   ```json
   {
     "status": "healthy",
     "mcp_connected": true,
     "tools_available": <number>
   }
   ```

2. **List available tools:**
   ```bash
   curl http://localhost:8000/tools
   ```

3. **Access interactive API docs:**
   Open your browser to: http://localhost:8000/docs

## Troubleshooting

### Issue: "Failed to connect to MCP server"

**Solutions:**
- Check that `SERVER_SCRIPT_PATH` points to a valid file (for local servers)
- Verify the server script is executable (Python scripts should have proper shebang)
- Check that the server script doesn't have syntax errors
- For GoHighLevel: Ensure Node.js and npm are installed (`node --version`, `npm --version`)

### Issue: "ModuleNotFoundError: No module named 'pydantic_settings'"

**Solution:**
- Make sure all dependencies are installed: `uv sync` or `pip install -e .`

### Issue: "ANTHROPIC_API_KEY not found"

**Solution:**
- Verify your `.env` file exists in the root directory
- Check that the API key is set correctly in `.env`
- Ensure the `.env` file is being loaded (check for typos)

### Issue: Server won't start

**Solutions:**
- Check Python version: `python --version` (should be 3.11+)
- Try installing dependencies again
- Check logs in `api/mcp_client.log`

## Next Steps

Once everything is set up:

1. **Test a query:**
   ```bash
   curl -X POST http://localhost:8000/query \
     -H "Content-Type: application/json" \
     -d '{"query": "What tools are available?"}'
   ```

2. **Call a tool directly:**
   ```bash
   curl -X POST http://localhost:8000/tools/call \
     -H "Content-Type: application/json" \
     -d '{
       "name": "<tool_name>",
       "args": {<tool_arguments>}
     }'
   ```

3. **Explore the API:**
   Visit http://localhost:8000/docs for interactive documentation

## Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [MCP Documentation](https://modelcontextprotocol.io/)
- [Anthropic API Documentation](https://docs.anthropic.com/)



