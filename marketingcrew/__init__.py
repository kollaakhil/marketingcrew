"""
MarketingCrew - Open source AI-powered marketing automation.
"""

from marketingcrew.agents.base import BaseAgent
from marketingcrew.agents.strategist import Strategist
from marketingcrew.agents.copywriter import Copywriter
from marketingcrew.agents.analyst import Analyst
from marketingcrew.orchestrator.crew import Crew

__version__ = "0.1.0"
__all__ = ["Crew", "BaseAgent", "Strategist", "Copywriter", "Analyst"]
