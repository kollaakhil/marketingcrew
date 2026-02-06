"""LLM interface for agent communication."""

import os
import httpx
from typing import Optional, List, Dict, Any


# Default to free DeepSeek model via OpenRouter
DEFAULT_MODEL = "deepseek/deepseek-r1-0528:free"
DEFAULT_BASE_URL = "https://openrouter.ai/api/v1"


async def get_llm_response(
    llm: Optional[str],
    messages: List[Dict[str, str]],
    temperature: float = 0.7,
    max_tokens: int = 4096
) -> str:
    """
    Get response from LLM.
    
    Args:
        llm: Model identifier (e.g., "openrouter/deepseek/deepseek-r1-0528:free")
        messages: Chat messages in OpenAI format
        temperature: Sampling temperature
        max_tokens: Maximum response tokens
        
    Returns:
        LLM response text
    """
    # Parse LLM identifier
    model, base_url, api_key = _parse_llm_config(llm)
    
    # Make API request
    async with httpx.AsyncClient(timeout=120.0) as client:
        response = await client.post(
            f"{base_url}/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
                "HTTP-Referer": "https://github.com/kollaakhil/marketingcrew",
                "X-Title": "MarketingCrew"
            },
            json={
                "model": model,
                "messages": messages,
                "temperature": temperature,
                "max_tokens": max_tokens
            }
        )
        
        if response.status_code != 200:
            raise Exception(f"LLM API error: {response.status_code} - {response.text}")
        
        data = response.json()
        return data["choices"][0]["message"]["content"]


def _parse_llm_config(llm: Optional[str]) -> tuple[str, str, str]:
    """
    Parse LLM configuration string.
    
    Supports formats:
    - None (use default)
    - "model-name" (use OpenRouter)
    - "openrouter/model-name"
    - "openai/model-name"
    
    Returns:
        (model, base_url, api_key)
    """
    # Check for API keys in environment
    openrouter_key = os.environ.get("OPENROUTER_API_KEY", "")
    openai_key = os.environ.get("OPENAI_API_KEY", "")
    
    if llm is None:
        # Use default free model
        if not openrouter_key:
            raise ValueError(
                "No LLM configured. Set OPENROUTER_API_KEY environment variable, "
                "or pass llm parameter. Get free key at https://openrouter.ai"
            )
        return DEFAULT_MODEL, DEFAULT_BASE_URL, openrouter_key
    
    # Parse provider prefix
    if "/" in llm:
        parts = llm.split("/", 1)
        if parts[0] == "openrouter":
            model = parts[1]
            return model, DEFAULT_BASE_URL, openrouter_key
        elif parts[0] == "openai":
            model = parts[1]
            return model, "https://api.openai.com/v1", openai_key
        else:
            # Assume it's a model path like "deepseek/deepseek-chat"
            return llm, DEFAULT_BASE_URL, openrouter_key
    
    # Plain model name, use OpenRouter
    return llm, DEFAULT_BASE_URL, openrouter_key


def get_available_free_models() -> List[str]:
    """Return list of recommended free models."""
    return [
        "deepseek/deepseek-r1-0528:free",
        "qwen/qwen3-coder:free", 
        "meta-llama/llama-3.3-70b-instruct:free",
        "google/gemma-3-27b-it:free",
    ]
