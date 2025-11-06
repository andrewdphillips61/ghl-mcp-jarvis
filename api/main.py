from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import Dict, Any
from contextlib import asynccontextmanager
from mcp_client import MCPClient
from dotenv import load_dotenv
from pydantic_settings import BaseSettings
import os

# Load .env from parent directory
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))


class Settings(BaseSettings):
    server_script_path: str = ""
    ghl_private_token: str = ""
    ghl_location_id: str = ""
    use_ghl_server: bool = False

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    import os
    client = MCPClient()
    try:
        if settings.use_ghl_server:
            # Connect to GoHighLevel MCP server
            if not settings.ghl_private_token or not settings.ghl_location_id:
                raise ValueError(
                    "GoHighLevel credentials required. Set GHL_PRIVATE_TOKEN and GHL_LOCATION_ID in .env"
                )
            connected = await client.connect_to_ghl_server(
                api_key=settings.ghl_private_token,
                location_id=settings.ghl_location_id
            )
        else:
            # Connect to default stdio server
            if not settings.server_script_path or not os.path.exists(settings.server_script_path):
                raise ValueError(
                    f"MCP server script not found at: {settings.server_script_path}\n"
                    "Please either:\n"
                    "1. Set SERVER_SCRIPT_PATH in .env to a valid MCP server script, OR\n"
                    "2. Set USE_GHL_SERVER=true and provide GHL_PRIVATE_TOKEN and GHL_LOCATION_ID"
                )
            connected = await client.connect_to_server(settings.server_script_path)
        
        if not connected:
            raise HTTPException(
                status_code=500, detail="Failed to connect to MCP server"
            )
        app.state.client = client
        yield
    except Exception as e:
        print(f"Error during lifespan: {e}")
        raise HTTPException(status_code=500, detail=str(e)) from e
    finally:
        # shutdown
        await client.cleanup()


app = FastAPI(title="MCP Client API", lifespan=lifespan)

# Setup templates
templates = Jinja2Templates(directory="templates")

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)


class QueryRequest(BaseModel):
    query: str


class Message(BaseModel):
    role: str
    content: Any


class ToolCall(BaseModel):
    name: str
    args: Dict[str, Any]


@app.get("/", response_class=HTMLResponse)
async def chat_interface(request: Request):
    """Serve the chat interface"""
    return templates.TemplateResponse("chat.html", {"request": request})


@app.post("/query")
async def process_query(request: QueryRequest):
    """Process a query and return the response"""
    try:
        messages = await app.state.client.process_query(request.query)
        return {"messages": messages}
    except Exception as e:
        error_message = str(e)
        
        # Check for specific API credit issues
        if "credit balance is too low" in error_message.lower():
            user_friendly_message = "🔴 API Credits Exhausted: Your Anthropic API key has insufficient credits. Please add credits to your Anthropic account or update your API key in the .env file."
        elif "invalid_request_error" in error_message.lower():
            user_friendly_message = f"🔴 API Request Error: {error_message}"
        elif "anthropic" in error_message.lower():
            user_friendly_message = f"🔴 Anthropic API Error: {error_message}"
        else:
            user_friendly_message = f"🔴 Server Error: {error_message}"
            
        # Return a user-friendly error response instead of raising HTTPException
        return {
            "messages": [
                {
                    "role": "assistant",
                    "content": user_friendly_message
                }
            ]
        }


@app.get("/tools")
async def get_tools():
    """Get the list of available tools"""
    try:
        tools = await app.state.client.get_mcp_tools()
        return {
            "tools": [
                {
                    "name": tool.name,
                    "description": tool.description,
                    "input_schema": tool.inputSchema,
                }
                for tool in tools
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/tools/call")
async def call_tool(tool_call: ToolCall):
    """Call a tool directly without using LLM"""
    try:
        result = await app.state.client.call_tool_directly(
            tool_call.name, tool_call.args
        )
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
async def health_check():
    """Health check endpoint to verify server and MCP connection status"""
    try:
        client = app.state.client
        is_connected = client.session is not None
        
        tools_count = 0
        if is_connected:
            try:
                tools = await client.get_mcp_tools()
                tools_count = len(tools)
            except:
                pass
        
        return {
            "status": "healthy" if is_connected else "unhealthy",
            "mcp_connected": is_connected,
            "tools_available": tools_count,
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "error": str(e),
            "mcp_connected": False,
            "tools_available": 0,
        }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
