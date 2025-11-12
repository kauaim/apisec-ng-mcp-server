# Use Python 3.12 slim image as base
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# Install system dependencies if needed
# Note: Currently no additional system dependencies are required
# RUN apt-get update && apt-get install -y --no-install-recommends \
#     <package-name> \
#     && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy the MCP server script
COPY apisec-ng-mcp-server.py .

# Make the script executable
RUN chmod +x apisec-ng-mcp-server.py

# Set the entrypoint
ENTRYPOINT ["python", "apisec-ng-mcp-server.py"]

# Labels for Docker metadata
LABEL org.opencontainers.image.title="APIsec NG MCP Server"
LABEL org.opencontainers.image.description="MCP server for interacting with the APIsec NG platform"
LABEL org.opencontainers.image.version="1.0.0"
LABEL org.opencontainers.image.authors="APIsec NG"
LABEL mcp.server.name="apisec-ng"
LABEL mcp.server.version="1.0.0"

