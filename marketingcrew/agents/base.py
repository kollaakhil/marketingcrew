"""Base agent class for all marketing agents."""

from abc import ABC, abstractmethod
from typing import Any, Optional
from pydantic import BaseModel, Field


class AgentConfig(BaseModel):
    """Configuration for an agent."""
    
    name: str = Field(description="Agent name")
    role: str = Field(description="Agent role/title")
    goal: str = Field(description="Agent's primary goal")
    backstory: str = Field(description="Agent's background and expertise")
    verbose: bool = Field(default=True, description="Whether to print agent thoughts")
    

class AgentResponse(BaseModel):
    """Response from an agent."""
    
    agent: str = Field(description="Agent name")
    task: str = Field(description="Task that was performed")
    output: Any = Field(description="Agent output")
    reasoning: Optional[str] = Field(default=None, description="Agent's reasoning")
    

class BaseAgent(ABC):
    """Base class for all marketing agents."""
    
    def __init__(
        self,
        llm: Optional[Any] = None,
        verbose: bool = True,
        **kwargs
    ):
        self.llm = llm
        self.verbose = verbose
        self.config = self._get_config()
        self._tools = self._get_tools()
        
    @abstractmethod
    def _get_config(self) -> AgentConfig:
        """Return agent configuration."""
        pass
    
    def _get_tools(self) -> list:
        """Return agent's tools. Override in subclass."""
        return []
    
    @property
    def name(self) -> str:
        return self.config.name
    
    @property
    def role(self) -> str:
        return self.config.role
    
    @property
    def goal(self) -> str:
        return self.config.goal
    
    @property
    def backstory(self) -> str:
        return self.config.backstory
    
    @property
    def system_prompt(self) -> str:
        """Generate system prompt for the agent."""
        return f"""You are {self.config.name}, a {self.config.role}.

ROLE: {self.config.role}
GOAL: {self.config.goal}

BACKGROUND:
{self.config.backstory}

GUIDELINES:
- Stay focused on your role and expertise
- Provide actionable, specific outputs
- Collaborate with other agents when referenced
- Be concise but thorough
- Use marketing best practices
"""

    async def execute(self, task: str, context: Optional[dict] = None) -> AgentResponse:
        """Execute a task. Override in subclass for custom behavior."""
        from marketingcrew.orchestrator.llm import get_llm_response
        
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": self._format_task(task, context)}
        ]
        
        response = await get_llm_response(self.llm, messages)
        
        return AgentResponse(
            agent=self.name,
            task=task,
            output=response,
            reasoning=None
        )
    
    def _format_task(self, task: str, context: Optional[dict] = None) -> str:
        """Format task with context."""
        prompt = f"TASK:\n{task}"
        
        if context:
            context_str = "\n".join(f"- {k}: {v}" for k, v in context.items())
            prompt = f"CONTEXT:\n{context_str}\n\n{prompt}"
            
        return prompt
    
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name={self.name!r}, role={self.role!r})"
