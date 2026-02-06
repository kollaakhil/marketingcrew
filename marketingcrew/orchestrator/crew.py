"""Crew orchestrator for coordinating multiple agents."""

import asyncio
from typing import Optional, List, Any, Union
from pydantic import BaseModel, Field

from marketingcrew.agents.base import BaseAgent
from marketingcrew.agents.strategist import Strategist
from marketingcrew.agents.copywriter import Copywriter
from marketingcrew.agents.analyst import Analyst


class CrewResult(BaseModel):
    """Result from a crew task."""
    
    task: str = Field(description="Original task")
    strategy: Optional[str] = Field(default=None, description="Strategy output")
    emails: Optional[List[Any]] = Field(default=None, description="Email content")
    subject_lines: Optional[List[str]] = Field(default=None, description="Subject lines")
    analysis: Optional[str] = Field(default=None, description="Analysis output")
    segments: Optional[str] = Field(default=None, description="Segment definitions")
    raw_outputs: dict = Field(default_factory=dict, description="Raw agent outputs")


class Crew:
    """
    Orchestrates multiple marketing agents to accomplish complex tasks.
    
    The Crew coordinates agents like Strategist, Copywriter, and Analyst
    to work together on marketing tasks.
    
    Example:
        ```python
        from marketingcrew import Crew
        
        crew = Crew()
        result = crew.run("Create a re-engagement email campaign")
        print(result.emails)
        ```
    """
    
    def __init__(
        self,
        agents: Optional[List[BaseAgent]] = None,
        llm: Optional[str] = None,
        verbose: bool = True
    ):
        """
        Initialize a Crew.
        
        Args:
            agents: List of agents to use. Defaults to Strategist, Copywriter, Analyst.
            llm: LLM to use (e.g., "openrouter/deepseek/deepseek-r1-0528:free")
            verbose: Whether to print progress
        """
        self.llm = llm
        self.verbose = verbose
        
        # Default agents if none provided
        if agents is None:
            self.agents = [
                Strategist(llm=llm, verbose=verbose),
                Copywriter(llm=llm, verbose=verbose),
                Analyst(llm=llm, verbose=verbose),
            ]
        else:
            self.agents = agents
            
        # Create agent lookup
        self._agents_by_type = {
            type(agent).__name__.lower(): agent
            for agent in self.agents
        }
        
    def _get_agent(self, agent_type: str) -> Optional[BaseAgent]:
        """Get agent by type name."""
        return self._agents_by_type.get(agent_type.lower())
    
    @property
    def strategist(self) -> Optional[Strategist]:
        return self._get_agent("strategist")
    
    @property
    def copywriter(self) -> Optional[Copywriter]:
        return self._get_agent("copywriter")
    
    @property
    def analyst(self) -> Optional[Analyst]:
        return self._get_agent("analyst")
    
    def run(self, task: str, **kwargs) -> CrewResult:
        """
        Run a task with the crew (synchronous).
        
        Args:
            task: Description of the marketing task
            **kwargs: Additional parameters
            
        Returns:
            CrewResult with outputs from relevant agents
        """
        return asyncio.run(self.arun(task, **kwargs))
    
    async def arun(self, task: str, **kwargs) -> CrewResult:
        """
        Run a task with the crew (async).
        
        Analyzes the task and delegates to appropriate agents.
        """
        if self.verbose:
            print(f"\n🚀 MarketingCrew starting task...")
            print(f"📋 Task: {task[:100]}...")
            print(f"👥 Agents: {', '.join(a.name for a in self.agents)}\n")
        
        result = CrewResult(task=task, raw_outputs={})
        
        # Determine which agents to use based on task
        task_lower = task.lower()
        
        # Strategy phase
        if self.strategist and any(kw in task_lower for kw in ["strategy", "campaign", "plan", "audience"]):
            if self.verbose:
                print(f"🧠 {self.strategist.name} (Strategist) is planning...")
            strategy = await self.strategist.create_strategy(
                business_goal=task,
                product_or_service=kwargs.get("product", "the product/service")
            )
            result.strategy = strategy
            result.raw_outputs["strategist"] = strategy
            if self.verbose:
                print(f"✅ Strategy complete\n")
        
        # Content phase
        if self.copywriter and any(kw in task_lower for kw in ["email", "copy", "content", "write", "campaign"]):
            if self.verbose:
                print(f"✍️  {self.copywriter.name} (Copywriter) is writing...")
            
            # Generate email content
            email = await self.copywriter.write_email(
                goal=task,
                audience=kwargs.get("audience", "target customers"),
                tone=kwargs.get("tone", "professional yet friendly")
            )
            result.emails = [email]
            
            # Generate subject lines
            subjects = await self.copywriter.write_subject_lines(
                email_topic=task,
                num_variants=5
            )
            result.subject_lines = subjects
            result.raw_outputs["copywriter"] = {"email": email, "subjects": subjects}
            if self.verbose:
                print(f"✅ Content complete\n")
        
        # Analysis phase
        if self.analyst and any(kw in task_lower for kw in ["segment", "analyze", "data", "performance", "test"]):
            if self.verbose:
                print(f"📊 {self.analyst.name} (Analyst) is analyzing...")
            
            if "segment" in task_lower:
                segments = await self.analyst.create_segments(
                    data_description=kwargs.get("data", "customer data"),
                    business_goal=task
                )
                result.segments = segments
                result.raw_outputs["analyst"] = segments
            
            if self.verbose:
                print(f"✅ Analysis complete\n")
        
        if self.verbose:
            print("🎉 Task complete!")
            
        return result
    
    # Convenience methods for common tasks
    
    def email_campaign(
        self,
        goal: str,
        audience: str,
        tone: str = "professional yet friendly",
        num_emails: int = 1
    ) -> CrewResult:
        """Create an email campaign."""
        return self.run(
            f"Create email campaign: {goal}",
            audience=audience,
            tone=tone
        )
    
    def ab_test(
        self,
        subject: str,
        variants: int = 5,
        optimize_for: str = "open_rate"
    ) -> List[str]:
        """Generate A/B test variants for subject lines."""
        return asyncio.run(
            self.copywriter.write_subject_lines(
                email_topic=subject,
                num_variants=variants
            )
        )
    
    def segment(
        self,
        data: str,
        goal: str,
        num_segments: int = 4
    ) -> str:
        """Create customer segments."""
        return asyncio.run(
            self.analyst.create_segments(
                data_description=data,
                business_goal=goal,
                num_segments=num_segments
            )
        )
    
    def strategy(
        self,
        goal: str,
        product: str,
        context: Optional[str] = None
    ) -> str:
        """Create marketing strategy."""
        return asyncio.run(
            self.strategist.create_strategy(
                business_goal=goal,
                product_or_service=product,
                current_situation=context
            )
        )
