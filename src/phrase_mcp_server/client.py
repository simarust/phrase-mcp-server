"""Phrase API client for making authenticated requests."""

import os
from typing import Any, Optional
import httpx
from dotenv import load_dotenv


class PhraseAPIClient:
    """Client for interacting with the Phrase Strings API."""
    
    BASE_URL = "https://api.phrase.com/v2"
    
    def __init__(self, api_token: Optional[str] = None):
        """Initialize the Phrase API client.
        
        Args:
            api_token: Phrase API access token. If not provided, will try to load from PHRASE_API_TOKEN env var.
        """
        load_dotenv()
        self.api_token = api_token or os.getenv("PHRASE_API_TOKEN")
        
        if not self.api_token:
            raise ValueError(
                "Phrase API token is required. Set PHRASE_API_TOKEN environment variable "
                "or pass api_token parameter."
            )
        
        self.client = httpx.AsyncClient(
            base_url=self.BASE_URL,
            headers={
                "Authorization": f"token {self.api_token}",
                "Content-Type": "application/json",
            },
            timeout=30.0,
        )
    
    async def close(self):
        """Close the HTTP client."""
        await self.client.aclose()
    
    async def get(self, endpoint: str, params: Optional[dict] = None) -> Any:
        """Make a GET request to the Phrase API.
        
        Args:
            endpoint: API endpoint (e.g., "/projects")
            params: Query parameters
            
        Returns:
            JSON response data
        """
        response = await self.client.get(endpoint, params=params)
        response.raise_for_status()
        return response.json()
    
    async def post(self, endpoint: str, data: Optional[dict] = None) -> Any:
        """Make a POST request to the Phrase API.
        
        Args:
            endpoint: API endpoint
            data: Request body data
            
        Returns:
            JSON response data
        """
        response = await self.client.post(endpoint, json=data)
        response.raise_for_status()
        return response.json()
    
    async def patch(self, endpoint: str, data: Optional[dict] = None) -> Any:
        """Make a PATCH request to the Phrase API.
        
        Args:
            endpoint: API endpoint
            data: Request body data
            
        Returns:
            JSON response data
        """
        response = await self.client.patch(endpoint, json=data)
        response.raise_for_status()
        return response.json()
    
    async def delete(self, endpoint: str) -> None:
        """Make a DELETE request to the Phrase API.
        
        Args:
            endpoint: API endpoint
        """
        response = await self.client.delete(endpoint)
        response.raise_for_status()
    
    # Project methods
    async def list_projects(self, page: int = 1, per_page: int = 25) -> list[dict]:
        """List all projects.
        
        Args:
            page: Page number
            per_page: Results per page
            
        Returns:
            List of projects
        """
        return await self.get("/projects", params={"page": page, "per_page": per_page})
    
    async def get_project(self, project_id: str) -> dict:
        """Get a specific project.
        
        Args:
            project_id: Project ID
            
        Returns:
            Project details
        """
        return await self.get(f"/projects/{project_id}")
    
    async def create_project(self, name: str, **kwargs) -> dict:
        """Create a new project.
        
        Args:
            name: Project name
            **kwargs: Additional project parameters
            
        Returns:
            Created project details
        """
        data = {"name": name, **kwargs}
        return await self.post("/projects", data=data)
    
    # Key methods
    async def list_keys(
        self, 
        project_id: str, 
        page: int = 1, 
        per_page: int = 25,
        q: Optional[str] = None,
    ) -> list[dict]:
        """List translation keys for a project.
        
        Args:
            project_id: Project ID
            page: Page number
            per_page: Results per page
            q: Query to filter keys
            
        Returns:
            List of translation keys
        """
        params = {"page": page, "per_page": per_page}
        if q:
            params["q"] = q
        return await self.get(f"/projects/{project_id}/keys", params=params)
    
    async def get_key(self, project_id: str, key_id: str) -> dict:
        """Get a specific translation key.
        
        Args:
            project_id: Project ID
            key_id: Key ID
            
        Returns:
            Key details
        """
        return await self.get(f"/projects/{project_id}/keys/{key_id}")
    
    async def create_key(
        self, 
        project_id: str, 
        name: str,
        description: Optional[str] = None,
        **kwargs
    ) -> dict:
        """Create a new translation key.
        
        Args:
            project_id: Project ID
            name: Key name
            description: Key description
            **kwargs: Additional key parameters
            
        Returns:
            Created key details
        """
        data = {"name": name}
        if description:
            data["description"] = description
        data.update(kwargs)
        return await self.post(f"/projects/{project_id}/keys", data=data)
    
    async def update_key(
        self,
        project_id: str,
        key_id: str,
        **kwargs
    ) -> dict:
        """Update a translation key.
        
        Args:
            project_id: Project ID
            key_id: Key ID
            **kwargs: Key parameters to update
            
        Returns:
            Updated key details
        """
        return await self.patch(f"/projects/{project_id}/keys/{key_id}", data=kwargs)
    
    async def delete_key(self, project_id: str, key_id: str) -> None:
        """Delete a translation key.
        
        Args:
            project_id: Project ID
            key_id: Key ID
        """
        await self.delete(f"/projects/{project_id}/keys/{key_id}")
    
    # Translation methods
    async def list_translations(
        self,
        project_id: str,
        page: int = 1,
        per_page: int = 25,
        locale_id: Optional[str] = None,
        q: Optional[str] = None,
    ) -> list[dict]:
        """List translations for a project.
        
        Args:
            project_id: Project ID
            page: Page number
            per_page: Results per page
            locale_id: Filter by locale ID
            q: Query to filter translations
            
        Returns:
            List of translations
        """
        params = {"page": page, "per_page": per_page}
        if locale_id:
            params["locale_id"] = locale_id
        if q:
            params["q"] = q
        return await self.get(f"/projects/{project_id}/translations", params=params)
    
    async def get_translation(
        self,
        project_id: str,
        translation_id: str
    ) -> dict:
        """Get a specific translation.
        
        Args:
            project_id: Project ID
            translation_id: Translation ID
            
        Returns:
            Translation details
        """
        return await self.get(f"/projects/{project_id}/translations/{translation_id}")
    
    async def create_translation(
        self,
        project_id: str,
        locale_id: str,
        key_id: str,
        content: str,
        **kwargs
    ) -> dict:
        """Create a new translation.
        
        Args:
            project_id: Project ID
            locale_id: Locale ID
            key_id: Key ID
            content: Translation content
            **kwargs: Additional translation parameters
            
        Returns:
            Created translation details
        """
        data = {
            "locale_id": locale_id,
            "key_id": key_id,
            "content": content,
            **kwargs
        }
        return await self.post(f"/projects/{project_id}/translations", data=data)
    
    async def update_translation(
        self,
        project_id: str,
        translation_id: str,
        content: str,
        **kwargs
    ) -> dict:
        """Update a translation.
        
        Args:
            project_id: Project ID
            translation_id: Translation ID
            content: Updated translation content
            **kwargs: Additional parameters to update
            
        Returns:
            Updated translation details
        """
        data = {"content": content, **kwargs}
        return await self.patch(
            f"/projects/{project_id}/translations/{translation_id}",
            data=data
        )
    
    # Locale methods
    async def list_locales(self, project_id: str, page: int = 1, per_page: int = 25) -> list[dict]:
        """List locales for a project.
        
        Args:
            project_id: Project ID
            page: Page number
            per_page: Results per page
            
        Returns:
            List of locales
        """
        return await self.get(
            f"/projects/{project_id}/locales",
            params={"page": page, "per_page": per_page}
        )
    
    async def get_locale(self, project_id: str, locale_id: str) -> dict:
        """Get a specific locale.
        
        Args:
            project_id: Project ID
            locale_id: Locale ID
            
        Returns:
            Locale details
        """
        return await self.get(f"/projects/{project_id}/locales/{locale_id}")
    
    async def create_locale(
        self,
        project_id: str,
        name: str,
        code: str,
        **kwargs
    ) -> dict:
        """Create a new locale.
        
        Args:
            project_id: Project ID
            name: Locale name
            code: Locale code (e.g., 'en', 'de')
            **kwargs: Additional locale parameters
            
        Returns:
            Created locale details
        """
        data = {"name": name, "code": code, **kwargs}
        return await self.post(f"/projects/{project_id}/locales", data=data)
