# Usage Examples

This document provides examples of how to use the MCP Client API with GoHighLevel.

## Setup

1. Create a `.env` file in the root directory:

```env
ANTHROPIC_API_KEY=your_anthropic_api_key_here
USE_GHL_SERVER=true
GHL_PRIVATE_TOKEN=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJsb2NhdGlvbl9pZCI6ImJ6WHVMb1pLZ0FMVlRpU0JhcFM1IiwidmVyc2lvbiI6MSwiaWF0IjoxNzYxMDc4NTE0NjQwLCJzdWIiOiJGcWg4dTZHSlg0WkR0WnZXRjRZaiJ9.Owxt0xehXsQRZL6JZxZ2rFMEKWJg-BDJ8k1GTsg-jtU
GHL_LOCATION_ID=bzXuLoZKgALVTiSBapS5
```

2. Start the server:
```bash
cd api
uvicorn main:app --reload
```

## API Endpoints

### Health Check
```bash
curl http://localhost:8000/health
```

### List Tools
```bash
curl http://localhost:8000/tools
```

### Query with LLM
```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query": "Get all contacts"}'
```

### Direct Tool Call
```bash
curl -X POST http://localhost:8000/tools/call \
  -H "Content-Type: application/json" \
  -d '{
    "name": "mcp_JobMachineSubaccount_contacts_get-contacts",
    "args": {
      "query_locationId": "bzXuLoZKgALVTiSBapS5",
      "query_limit": 10
    }
  }'
```

Visit http://localhost:8000/docs for interactive API documentation!
