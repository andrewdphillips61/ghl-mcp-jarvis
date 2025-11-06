#!/bin/bash
# Alternative script using Python directly if uv doesn't work

cd "$(dirname "$0")/api"
echo "Starting MCP Client server..."
echo "Server will be available at: http://localhost:8000"
echo "API docs will be available at: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Try using Python with uv module
python3 -m uv run uvicorn main:app --reload 2>/dev/null || \
# Fallback to uvicorn directly if uv module doesn't work
python3 -m uvicorn main:app --reload



