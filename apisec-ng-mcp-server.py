#!/usr/bin/env python3
"""
APIsec NG MCP Server

This MCP server provides tools to interact with the APIsec NG platform:
- Create applications (OAS, GraphQL, Postman)
- Start security scans
- Review scan results and detections
- Manage applications
"""

import os
import json
from typing import Optional, List, Dict, Any
from pathlib import Path
import httpx
from fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("APIsec NG")

# Configuration
API_BASE_URL = os.getenv("APISEC_API_URL", "https://api.apisecapps.com/v1")
API_TOKEN = os.getenv("APISEC_API_TOKEN", "")

if not API_TOKEN:
    print("Warning: APISEC_API_TOKEN environment variable not set. Please configure it.")


def get_headers() -> Dict[str, str]:
    """Get headers for API requests."""
    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
    }
    if API_TOKEN:
        headers["Authorization"] = f"Bearer {API_TOKEN}"
    return headers


@mcp.tool()
def create_oas_application(
    application_name: str,
    oas_url: Optional[str] = None,
    file_path: Optional[str] = None,
    origin: str = "TENANT_PORTAL"
) -> str:
    """
    Create a new application using an OpenAPI Specification (OAS) file or URL.
    
    Args:
        application_name: Name of the application
        oas_url: URL that can fetch OAS content without authentication (optional if file_path provided)
        file_path: Path to OAS file to upload (optional if oas_url provided)
        origin: Origin value (default: TENANT_PORTAL)
    
    Returns:
        JSON string with application ID and host URLs
    """
    if not oas_url and not file_path:
        return json.dumps({"error": "Either oas_url or file_path must be provided"})
    
    url = f"{API_BASE_URL}/applications/oas"
    headers = {"Accept": "application/json"}
    if API_TOKEN:
        headers["Authorization"] = f"Bearer {API_TOKEN}"
    
    files = None
    data = {
        "applicationName": application_name,
        "origin": origin
    }
    
    if oas_url:
        data["oasUrl"] = oas_url
    elif file_path:
        file_path_obj = Path(file_path)
        if not file_path_obj.exists():
            return json.dumps({"error": f"File not found: {file_path}"})
        files = {
            "fileUpload": (file_path_obj.name, open(file_path_obj, "rb"), "application/json")
        }
    
    try:
        with httpx.Client() as client:
            response = client.post(url, headers=headers, data=data, files=files)
            response.raise_for_status()
            return json.dumps(response.json(), indent=2)
    except httpx.HTTPError as e:
        return json.dumps({"error": f"HTTP error: {str(e)}"})
    except Exception as e:
        return json.dumps({"error": f"Error: {str(e)}"})
    finally:
        if files and "fileUpload" in files:
            files["fileUpload"][1].close()


@mcp.tool()
def create_graphql_application(
    application_name: str,
    sdl_url: Optional[str] = None,
    file_path: Optional[str] = None,
    origin: str = "TENANT_PORTAL"
) -> str:
    """
    Create a new application using a GraphQL SDL file or URL.
    
    Args:
        application_name: Name of the application
        sdl_url: URL that can fetch GraphQL SDL content without authentication (optional if file_path provided)
        file_path: Path to GraphQL SDL file to upload (optional if sdl_url provided)
        origin: Origin value (default: TENANT_PORTAL)
    
    Returns:
        JSON string with application ID and host URLs
    """
    if not sdl_url and not file_path:
        return json.dumps({"error": "Either sdl_url or file_path must be provided"})
    
    url = f"{API_BASE_URL}/applications/graphql"
    headers = {"Accept": "application/json"}
    if API_TOKEN:
        headers["Authorization"] = f"Bearer {API_TOKEN}"
    
    files = None
    data = {
        "applicationName": application_name,
        "origin": origin
    }
    
    if sdl_url:
        data["sdlUrl"] = sdl_url
    elif file_path:
        file_path_obj = Path(file_path)
        if not file_path_obj.exists():
            return json.dumps({"error": f"File not found: {file_path}"})
        files = {
            "fileUpload": (file_path_obj.name, open(file_path_obj, "rb"), "text/plain")
        }
    
    try:
        with httpx.Client() as client:
            response = client.post(url, headers=headers, data=data, files=files)
            response.raise_for_status()
            return json.dumps(response.json(), indent=2)
    except httpx.HTTPError as e:
        return json.dumps({"error": f"HTTP error: {str(e)}"})
    except Exception as e:
        return json.dumps({"error": f"Error: {str(e)}"})
    finally:
        if files and "fileUpload" in files:
            files["fileUpload"][1].close()


@mcp.tool()
def create_postman_application(
    application_name: str,
    collection_url: Optional[str] = None,
    file_path: Optional[str] = None,
    collection_id: Optional[str] = None,
    api_key: Optional[str] = None,
    origin: str = "TENANT_PORTAL"
) -> str:
    """
    Create a new application using a Postman collection file or URL.
    
    Args:
        application_name: Name of the application
        collection_url: URL that can fetch Postman collection content (optional)
        file_path: Path to Postman collection file to upload (optional)
        collection_id: Postman collection ID (optional)
        api_key: Postman API key (optional)
        origin: Origin value (default: TENANT_PORTAL)
    
    Returns:
        JSON string with application ID and host URLs
    """
    if not collection_url and not file_path and not collection_id:
        return json.dumps({"error": "Either collection_url, file_path, or collection_id must be provided"})
    
    url = f"{API_BASE_URL}/applications/postman"
    headers = {"Accept": "application/json"}
    if API_TOKEN:
        headers["Authorization"] = f"Bearer {API_TOKEN}"
    
    files = None
    data = {
        "applicationName": application_name,
        "origin": origin
    }
    
    if collection_url:
        data["collectionUrl"] = collection_url
    elif collection_id:
        data["collectionId"] = collection_id
        if api_key:
            data["apiKey"] = api_key
    elif file_path:
        file_path_obj = Path(file_path)
        if not file_path_obj.exists():
            return json.dumps({"error": f"File not found: {file_path}"})
        files = {
            "fileUpload": (file_path_obj.name, open(file_path_obj, "rb"), "application/json")
        }
    
    try:
        with httpx.Client() as client:
            response = client.post(url, headers=headers, data=data, files=files)
            response.raise_for_status()
            return json.dumps(response.json(), indent=2)
    except httpx.HTTPError as e:
        return json.dumps({"error": f"HTTP error: {str(e)}"})
    except Exception as e:
        return json.dumps({"error": f"Error: {str(e)}"})
    finally:
        if files and "fileUpload" in files:
            files["fileUpload"][1].close()


@mcp.tool()
def start_scan(
    application_id: str,
    instance_id: str,
    endpoint_ids: Optional[List[str]] = None,
    scan_with_auth_id: Optional[str] = None
) -> str:
    """
    Start a security scan for a specific application instance.
    
    Args:
        application_id: The application ID
        instance_id: The instance ID
        endpoint_ids: List of endpoint IDs to scan (optional, scans all if not provided)
        scan_with_auth_id: Authentication ID to use for the scan (optional)
    
    Returns:
        JSON string with scan ID
    """
    url = f"{API_BASE_URL}/applications/{application_id}/instances/{instance_id}/scan"
    headers = get_headers()
    
    payload = {}
    if endpoint_ids:
        payload["endpointIds"] = endpoint_ids
    if scan_with_auth_id:
        payload["scanWithAuthId"] = scan_with_auth_id
    
    try:
        with httpx.Client() as client:
            response = client.post(url, headers=headers, json=payload)
            response.raise_for_status()
            return json.dumps(response.json(), indent=2)
    except httpx.HTTPError as e:
        return json.dumps({"error": f"HTTP error: {str(e)}"})
    except Exception as e:
        return json.dumps({"error": f"Error: {str(e)}"})


@mcp.tool()
def get_scan_details(
    application_id: str,
    instance_id: str,
    scan_id: str
) -> str:
    """
    Get details of a specific scan.
    
    Args:
        application_id: The application ID
        instance_id: The instance ID
        scan_id: The scan ID
    
    Returns:
        JSON string with scan details including status, results, and progress
    """
    url = f"{API_BASE_URL}/applications/{application_id}/instances/{instance_id}/scans/{scan_id}"
    headers = get_headers()
    
    try:
        with httpx.Client() as client:
            response = client.get(url, headers=headers)
            response.raise_for_status()
            return json.dumps(response.json(), indent=2)
    except httpx.HTTPError as e:
        return json.dumps({"error": f"HTTP error: {str(e)}"})
    except Exception as e:
        return json.dumps({"error": f"Error: {str(e)}"})


@mcp.tool()
def get_detections(
    application_id: str,
    instance_id: str,
    include_metadata: bool = True,
    exclude_false_positives: bool = True
) -> str:
    """
    Get security detections (findings) for an application instance.
    
    Args:
        application_id: The application ID
        instance_id: The instance ID
        include_metadata: Whether to include metadata in the response (default: True)
        exclude_false_positives: Whether to exclude false positive detections (default: True)
    
    Returns:
        JSON string with detection details, descriptions, and remediations
    """
    url = f"{API_BASE_URL}/applications/{application_id}/instances/{instance_id}/detections"
    headers = get_headers()
    
    params = {}
    if include_metadata:
        params["include"] = "metadata"
    if exclude_false_positives:
        params["excludeDetectionsWithStatus"] = "FALSE_POSITIVE"
    
    try:
        with httpx.Client() as client:
            response = client.get(url, headers=headers, params=params)
            response.raise_for_status()
            return json.dumps(response.json(), indent=2)
    except httpx.HTTPError as e:
        return json.dumps({"error": f"HTTP error: {str(e)}"})
    except Exception as e:
        return json.dumps({"error": f"Error: {str(e)}"})


@mcp.tool()
def get_detection_by_id(
    application_id: str,
    instance_id: str,
    detection_id: str
) -> str:
    """
    Get details of a specific security detection.
    
    Args:
        application_id: The application ID
        instance_id: The instance ID
        detection_id: The detection ID
    
    Returns:
        JSON string with specific detection details, descriptions, and remediations
    """
    url = f"{API_BASE_URL}/applications/{application_id}/instances/{instance_id}/detections/{detection_id}"
    headers = get_headers()
    
    try:
        with httpx.Client() as client:
            response = client.get(url, headers=headers)
            response.raise_for_status()
            return json.dumps(response.json(), indent=2)
    except httpx.HTTPError as e:
        return json.dumps({"error": f"HTTP error: {str(e)}"})
    except Exception as e:
        return json.dumps({"error": f"Error: {str(e)}"})


@mcp.tool()
def get_all_applications(
    next_token: Optional[str] = None
) -> str:
    """
    Get a list of all applications (paginated).
    
    Args:
        next_token: Token for pagination to get the next batch of applications (optional)
    
    Returns:
        JSON string with paginated list of applications
    """
    url = f"{API_BASE_URL}/applications"
    headers = get_headers()
    
    params = {}
    if next_token:
        params["nextToken"] = next_token
    
    try:
        with httpx.Client() as client:
            response = client.get(url, headers=headers, params=params)
            response.raise_for_status()
            return json.dumps(response.json(), indent=2)
    except httpx.HTTPError as e:
        return json.dumps({"error": f"HTTP error: {str(e)}"})
    except Exception as e:
        return json.dumps({"error": f"Error: {str(e)}"})


@mcp.tool()
def get_application_by_id(
    application_id: str
) -> str:
    """
    Get details of a specific application by its ID.
    
    Args:
        application_id: The application ID
    
    Returns:
        JSON string with application details
    """
    url = f"{API_BASE_URL}/applications/{application_id}"
    headers = get_headers()
    
    try:
        with httpx.Client() as client:
            response = client.get(url, headers=headers)
            response.raise_for_status()
            return json.dumps(response.json(), indent=2)
    except httpx.HTTPError as e:
        return json.dumps({"error": f"HTTP error: {str(e)}"})
    except Exception as e:
        return json.dumps({"error": f"Error: {str(e)}"})


@mcp.tool()
def get_owasp_coverage(
    application_id: str,
    instance_id: str
) -> str:
    """
    Get OWASP coverage report for an application instance.
    
    Args:
        application_id: The application ID
        instance_id: The instance ID
    
    Returns:
        JSON string with OWASP coverage report
    """
    url = f"{API_BASE_URL}/applications/{application_id}/instances/{instance_id}/owasp-coverage"
    headers = get_headers()
    
    try:
        with httpx.Client() as client:
            response = client.get(url, headers=headers)
            response.raise_for_status()
            return json.dumps(response.json(), indent=2)
    except httpx.HTTPError as e:
        return json.dumps({"error": f"HTTP error: {str(e)}"})
    except Exception as e:
        return json.dumps({"error": f"Error: {str(e)}"})


if __name__ == "__main__":
    mcp.run()

