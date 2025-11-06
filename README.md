# MCP Client with GoHighLevel Integration

A powerful **Model Context Protocol (MCP) client** built with FastAPI that enables seamless integration between Claude AI and GoHighLevel CRM. This application provides both a web interface and REST API for interacting with GoHighLevel's 253+ tools through natural language queries.

## 🚀 Features

- **🤖 Claude AI Integration**: Uses Anthropic's Claude 3.5 Haiku for intelligent tool selection and execution
- **🔧 253+ GoHighLevel Tools**: Full access to GoHighLevel's comprehensive CRM toolkit
- **🌐 Web Interface**: Interactive chat interface for natural language queries
- **📡 REST API**: Programmatic access to all MCP tools and functionality
- **🔄 Real-time Communication**: Live connection to GoHighLevel MCP server
- **📊 Health Monitoring**: Built-in health checks and status monitoring
- **🛡️ Error Handling**: Comprehensive error handling with user-friendly messages

## 🛠️ Prerequisites

- **Python 3.11+**
- **Node.js and npm** (for GoHighLevel MCP server)
- **Anthropic API Key** ([Get one here](https://console.anthropic.com/))
- **GoHighLevel Account** with API access

## ⚡ Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/mcp-client-python.git
cd mcp-client-python
```

### 2. Install Dependencies
```bash
pip install -e .
```

### 3. Configure Environment Variables
Create a `.env` file in the root directory:

```env
# MCP Client Configuration

# Anthropic API Key for Claude LLM
ANTHROPIC_API_KEY=your_anthropic_api_key_here

# GoHighLevel MCP Server Configuration
USE_GHL_SERVER=true
GHL_API_KEY=your_ghl_private_integration_token_here
GHL_LOCATION_ID=your_ghl_location_id_here
GHL_BASE_URL=https://services.leadconnectorhq.com
```

### 4. Launch the Application
```bash
cd api
python3 -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 5. Access the Application
- **Web Interface**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

## 🔧 Configuration

### GoHighLevel Setup

1. **Get Private Integration Token**:
   - Go to GoHighLevel Settings → Integrations
   - Create a new Private Integration
   - Copy the Private Integration Token (starts with `pit-`)

2. **Find Location ID**:
   - In GoHighLevel, go to Settings → Company Settings
   - Copy your Location ID from the URL or settings

3. **Update Environment Variables**:
   ```env
   GHL_API_KEY=pit-your-private-integration-token
   GHL_LOCATION_ID=your-location-id
   ```

### Anthropic Claude Setup

1. **Get API Key**:
   - Visit [Anthropic Console](https://console.anthropic.com/)
   - Create an account and get your API key
   - Add credits to your account

2. **Update Environment Variable**:
   ```env
   ANTHROPIC_API_KEY=sk-ant-api03-your-api-key
   ```

## 📖 Usage

### Web Interface

1. Open http://localhost:8000 in your browser
2. Type natural language queries like:
   - "Show me all contacts created this week"
   - "Create a new contact for John Doe"
   - "List all active campaigns"
   - "Get analytics for last month"

### REST API

#### Process Natural Language Query
```bash
curl -X POST "http://localhost:8000/query" \
     -H "Content-Type: application/json" \
     -d '{"query": "Show me all contacts from this week"}'
```

#### Call Tool Directly
```bash
curl -X POST "http://localhost:8000/tools/call" \
     -H "Content-Type: application/json" \
     -d '{"name": "contacts_list", "args": {"limit": 10}}'
```

#### Get Available Tools
```bash
curl "http://localhost:8000/tools"
```

#### Health Check
```bash
curl "http://localhost:8000/health"
```

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Web Client    │───▶│  FastAPI Server │───▶│  Claude AI API  │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                │
                                ▼
                       ┌─────────────────┐
                       │ GoHighLevel MCP │
                       │    Server       │
                       └─────────────────┘
                                │
                                ▼
                       ┌─────────────────┐
                       │ GoHighLevel API │
                       │   (253+ Tools)  │
                       └─────────────────┘
```

## 📁 Project Structure

```
mcp-client-python/
├── api/
│   ├── main.py              # FastAPI application
│   ├── mcp_client.py        # MCP client implementation
│   ├── utils/
│   │   └── logger.py        # Logging utilities
│   ├── templates/
│   │   └── chat.html        # Web interface
│   └── static/              # Static assets
├── conversations/           # Chat logs (auto-generated)
├── .env                    # Environment variables
├── pyproject.toml          # Project dependencies
└── README.md               # This file
```

## 🔍 Available GoHighLevel Tools

The MCP server provides access to 253+ GoHighLevel tools including:

- **👥 Contacts Management**: Create, update, search, and manage contacts
- **📧 Email Marketing**: Send emails, manage campaigns, track opens/clicks
- **📱 SMS/MMS**: Send text messages, manage conversations
- **📞 Call Management**: Make calls, track call history, voicemail
- **🎯 Marketing Automation**: Workflows, triggers, campaigns
- **💰 Sales Pipeline**: Opportunities, deals, sales tracking
- **📊 Analytics & Reporting**: Performance metrics, conversion tracking
- **🗓️ Calendar & Appointments**: Scheduling, availability management
- **💳 Payments & Invoicing**: Process payments, manage invoices
- **🏷️ Tags & Custom Fields**: Organization and segmentation tools

## 🐛 Troubleshooting

### Common Issues

1. **"ANTHROPIC_API_KEY environment variable is required"**
   - Ensure your `.env` file is in the root directory
   - Verify the API key is correct and has sufficient credits

2. **"The token does not have access to this location"**
   - Verify your Location ID is correct
   - Ensure your Private Integration Token has proper permissions

3. **"Failed to connect to MCP server"**
   - Check that Node.js and npm are installed
   - Verify GoHighLevel credentials are correct
   - Check internet connectivity

### Debug Mode

Run with debug logging:
```bash
export LOG_LEVEL=DEBUG
python3 -m uvicorn main:app --reload
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Anthropic](https://anthropic.com/) for Claude AI
- [GoHighLevel](https://gohighlevel.com/) for the comprehensive CRM platform
- [Model Context Protocol](https://modelcontextprotocol.io/) for the communication standard
- [FastAPI](https://fastapi.tiangolo.com/) for the excellent web framework

## 📞 Support

For support and questions:
- Create an issue in this repository
- Check the [GoHighLevel API Documentation](https://highlevel.stoplight.io/)
- Review the [Anthropic API Documentation](https://docs.anthropic.com/)

---

**⭐ If this project helped you, please give it a star!**