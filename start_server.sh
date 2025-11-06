#!/bin/bash
# Script to start the MCP Client server

# Add Python bin directory to PATH if uv is not found
if ! command -v uv &> /dev/null; then
    export PATH="/Library/Frameworks/Python.framework/Versions/3.13/bin:$PATH"
fi

cd "$(dirname "$0")/api"
echo "Starting MCP Client server..."
echo "Server will be available at: http://localhost:8000"
echo "API docs will be available at: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

uv run uvicorn main:app --reload

