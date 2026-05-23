"""AI Client — API client for LLM-powered legal analysis.

Provides chain-of-thought prompting, token usage tracking, and
structured output parsing for legal document analysis tasks.
"""

import json
import os
from dataclasses import dataclass, field
from typing import Any, Optional

import httpx


@dataclass
class TokenUsage:
    """Track token consumption across API calls."""
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0
    requests: int = 0
    estimated_cost_usd: float = 0.0

    def __add__(self, other: "TokenUsage") -> "TokenUsage":
        return TokenUsage(
            prompt_tokens=self.prompt_tokens + other.prompt_tokens,
            completion_tokens=self.completion_tokens + other.completion_tokens,
            total_tokens=self.total_tokens + other.total_tokens,
            requests=self.requests + other.requests,
            estimated_cost_usd=self.estimated_cost_usd + other.estimated_cost_usd,
        )

    def __iadd__(self, other: "TokenUsage") -> "TokenUsage":
        self.prompt_tokens += other.prompt_tokens
        self.completion_tokens += other.completion_tokens
        self.total_tokens += other.total_tokens
        self.requests += other.requests
        self.estimated_cost_usd += other.estimated_cost_usd
        return self


# Approximate cost per 1K tokens by model (input/output)
MODEL_COSTS: dict[str, tuple[float, float]] = {
    "gpt-4o": (0.005, 0.015),
    "gpt-4o-mini": (0.00015, 0.0006),
    "gpt-4-turbo": (0.01, 0.03),
    "claude-3-opus": (0.015, 0.075),
    "claude-3-sonnet": (0.003, 0.015),
    "claude-3-haiku": (0.00025, 0.00125),
}


@dataclass
class AIResponse:
    """Structured response from an AI API call."""
    content: str
    token_usage: TokenUsage
    model: str
    finish_reason: str = "stop"
    raw_response: Optional[dict] = None


class AIClient:
    """Client for LLM API calls with chain-of-thought prompting.

    Supports OpenAI-compatible APIs (OpenAI, Azure, Anthropic via proxy,
    local LLM servers). Handles token tracking and cost estimation.
    """

    DEFAULT_SYSTEM_PROMPT = (
        "You are LexiGuard, an expert legal analysis AI. "
        "You provide thorough, structured analysis of legal documents. "
        "Always reason step by step. Flag risks clearly. "
        "Provide actionable recommendations. "
        "Use plain language that non-lawyers can understand."
    )

    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        model: Optional[str] = None,
        timeout: float = 120.0,
    ):
        """Initialize the AI client.

        Args:
            api_key: API key (defaults to OPENAI_API_KEY env var).
            base_url: API base URL (defaults to OpenAI).
            model: Model to use (defaults to gpt-4o-mini).
            timeout: Request timeout in seconds.
        """
        self.api_key = api_key or os.environ.get("OPENAI_API_KEY", "")
        self.base_url = base_url or os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1")
        self.model = model or os.environ.get("LEXIGUARD_MODEL", "gpt-4o-mini")
        self.timeout = timeout
        self._client: Optional[httpx.AsyncClient] = None

    async def _get_client(self) -> httpx.AsyncClient:
        """Get or create the HTTP client."""
        if self._client is None or self._client.is_closed:
            self._client = httpx.AsyncClient(
                base_url=self.base_url,
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                },
                timeout=httpx.Timeout(self.timeout),
            )
        return self._client

    async def close(self) -> None:
        """Close the HTTP client."""
        if self._client and not self._client.is_closed:
            await self._client.aclose()

    async def analyze(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        chain_of_thought: bool = True,
        temperature: float = 0.3,
        max_tokens: int = 4096,
    ) -> AIResponse:
        """Send an analysis prompt to the AI model.

        Args:
            prompt: The analysis prompt.
            system_prompt: System prompt override.
            chain_of_thought: If True, prepend reasoning instructions.
            temperature: Sampling temperature (lower = more deterministic).
            max_tokens: Maximum response tokens.

        Returns:
            AIResponse with content and token usage.
        """
        system = system_prompt or self.DEFAULT_SYSTEM_PROMPT
        if chain_of_thought:
            system += (
                "\n\nThink step by step. Structure your analysis as follows:\n"
                "1. Classification — What type of clause is this?\n"
                "2. Legal Basis — What laws/frameworks apply?\n"
                "3. Risk Assessment — What risks does this pose?\n"
                "4. Jurisdiction — How does this vary by jurisdiction?\n"
                "5. Ambiguity — Are there vague terms?\n"
                "6. Enforcement — How enforceable is this?\n"
                "7. Negotiation — What can be negotiated?\n"
                "8. Compliance — Which regulations apply?\n"
                "9. Financial Exposure — What's the financial risk?\n"
                "10. Remediation — How can this be improved?\n"
                "11. Confidence — How confident is this analysis?\n"
                "12. Summary — Plain language explanation.\n"
            )

        messages = [
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ]

        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }

        client = await self._get_client()
        response = await client.post("/chat/completions", json=payload)
        response.raise_for_status()
        data = response.json()

        # Extract usage
        usage_data = data.get("usage", {})
        usage = TokenUsage(
            prompt_tokens=usage_data.get("prompt_tokens", 0),
            completion_tokens=usage_data.get("completion_tokens", 0),
            total_tokens=usage_data.get("total_tokens", 0),
            requests=1,
        )

        # Estimate cost
        input_cost, output_cost = MODEL_COSTS.get(self.model, (0.003, 0.015))
        usage.estimated_cost_usd = (
            (usage.prompt_tokens / 1000 * input_cost) +
            (usage.completion_tokens / 1000 * output_cost)
        )

        content = data["choices"][0]["message"]["content"]
        finish_reason = data["choices"][0].get("finish_reason", "stop")

        return AIResponse(
            content=content,
            token_usage=usage,
            model=self.model,
            finish_reason=finish_reason,
            raw_response=data,
        )

    async def structured_analyze(
        self,
        prompt: str,
        output_schema: dict[str, Any],
        system_prompt: Optional[str] = None,
    ) -> dict[str, Any]:
        """Send a prompt expecting structured JSON output.

        Args:
            prompt: The analysis prompt.
            output_schema: Expected JSON schema for the response.
            system_prompt: System prompt override.

        Returns:
            Parsed JSON response as a dict.
        """
        schema_instruction = (
            f"\n\nRespond ONLY with valid JSON matching this schema:\n"
            f"{json.dumps(output_schema, indent=2)}"
        )
        full_system = (system_prompt or self.DEFAULT_SYSTEM_PROMPT) + schema_instruction

        response = await self.analyze(
            prompt=prompt,
            system_prompt=full_system,
            chain_of_thought=False,
            temperature=0.1,
        )

        # Parse JSON from response (handle markdown code blocks)
        content = response.content.strip()
        if content.startswith("```"):
            # Remove code block markers
            lines = content.split("\n")
            content = "\n".join(lines[1:-1] if lines[-1].strip() == "```" else lines[1:])

        try:
            return json.loads(content)
        except json.JSONDecodeError:
            return {
                "error": "Failed to parse JSON response",
                "raw_content": response.content,
                "token_usage": response.token_usage,
            }
