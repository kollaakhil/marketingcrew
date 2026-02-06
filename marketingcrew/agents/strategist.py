"""Strategist agent for campaign planning."""

from typing import Optional, List
from pydantic import BaseModel, Field

from marketingcrew.agents.base import BaseAgent, AgentConfig


class CampaignStrategy(BaseModel):
    """Campaign strategy output."""
    
    name: str = Field(description="Campaign name")
    objective: str = Field(description="Primary objective")
    target_audience: str = Field(description="Target audience description")
    key_messages: List[str] = Field(description="Key messages to communicate")
    channels: List[str] = Field(description="Marketing channels to use")
    timeline: str = Field(description="Campaign timeline")
    success_metrics: List[str] = Field(description="KPIs to measure")
    risks: List[str] = Field(description="Potential risks and mitigations")


class Strategist(BaseAgent):
    """
    AI Strategist agent for marketing campaign planning.
    
    Develops comprehensive marketing strategies, defines target audiences,
    sets objectives, and creates campaign roadmaps.
    """
    
    def _get_config(self) -> AgentConfig:
        return AgentConfig(
            name="Alex",
            role="Chief Marketing Strategist",
            goal="Develop data-driven marketing strategies that align with business objectives and maximize ROI",
            backstory="""Alex is a strategic marketing leader with 15+ years of experience 
leading campaigns for Fortune 500 companies and high-growth startups.

Background:
- Former VP of Marketing at two successful startups (1 exit, 1 IPO)
- Led $50M+ annual marketing budgets at enterprise companies
- MBA from Wharton, started career at McKinsey

Expertise:
- Go-to-market strategy and product launches
- Customer segmentation and persona development
- Multi-channel campaign orchestration
- Marketing analytics and attribution
- Brand positioning and messaging frameworks

Alex's approach: Start with the customer, work backwards. Every strategy 
must tie to measurable business outcomes. Test, learn, iterate.

Favorite frameworks: Jobs-to-be-Done, STP (Segmentation-Targeting-Positioning), 
RACE (Reach-Act-Convert-Engage), Pirate Metrics (AARRR)."""
        )
    
    async def create_strategy(
        self,
        business_goal: str,
        product_or_service: str,
        current_situation: Optional[str] = None,
        constraints: Optional[str] = None
    ) -> str:
        """Create a comprehensive marketing strategy."""
        
        context_section = ""
        if current_situation:
            context_section += f"\nCURRENT SITUATION:\n{current_situation}"
        if constraints:
            context_section += f"\nCONSTRAINTS:\n{constraints}"
        
        task = f"""Develop a comprehensive marketing strategy.

BUSINESS GOAL: {business_goal}
PRODUCT/SERVICE: {product_or_service}
{context_section}

Create a strategy covering:

1. SITUATION ANALYSIS
   - Market context
   - Key challenges
   - Opportunities

2. TARGET AUDIENCE
   - Primary segment
   - Secondary segments
   - Persona summary

3. POSITIONING
   - Unique value proposition
   - Key differentiators
   - Competitive positioning

4. CAMPAIGN OBJECTIVES
   - Primary objective (SMART goal)
   - Secondary objectives
   - Success metrics/KPIs

5. CHANNEL STRATEGY
   - Primary channels
   - Channel-specific tactics
   - Integration approach

6. MESSAGING FRAMEWORK
   - Core message
   - Supporting messages
   - Proof points

7. TIMELINE & PHASES
   - Phase breakdown
   - Key milestones
   - Dependencies

8. BUDGET ALLOCATION (relative %)
   - By channel
   - By phase

9. RISKS & MITIGATIONS
   - Top 3 risks
   - Mitigation strategies

Be specific and actionable. This should be ready to execute.
"""
        
        response = await self.execute(task)
        return response.output
    
    async def define_audience(
        self,
        product: str,
        business_context: str
    ) -> str:
        """Define target audience and create personas."""
        
        task = f"""Define the target audience for this product/campaign.

PRODUCT: {product}
CONTEXT: {business_context}

Create detailed audience definition:

1. PRIMARY SEGMENT
   - Demographics
   - Psychographics  
   - Behaviors
   - Pain points
   - Goals/aspirations

2. BUYER PERSONA
   Name: [Give them a name]
   Role: 
   Age range:
   Location:
   Goals:
   Challenges:
   How they find solutions:
   Objections to buying:
   Decision criteria:

3. SECONDARY SEGMENTS
   - Who else might buy?
   - How do they differ?

4. ANTI-PERSONAS
   - Who is NOT the target?
   - Why exclude them?

5. CUSTOMER JOURNEY
   - Awareness stage triggers
   - Consideration factors
   - Decision drivers
   - Post-purchase needs

Be specific. Use realistic details that help the team visualize real customers.
"""
        
        response = await self.execute(task)
        return response.output
    
    async def plan_campaign(
        self,
        campaign_type: str,
        objective: str,
        audience: str,
        duration: str = "4 weeks",
        budget: Optional[str] = None
    ) -> str:
        """Plan a specific marketing campaign."""
        
        budget_section = f"\nBUDGET: {budget}" if budget else ""
        
        task = f"""Plan a detailed marketing campaign.

CAMPAIGN TYPE: {campaign_type}
OBJECTIVE: {objective}
TARGET AUDIENCE: {audience}
DURATION: {duration}{budget_section}

Provide a detailed campaign plan:

1. CAMPAIGN OVERVIEW
   - Name
   - Theme/hook
   - Key message

2. GOALS & KPIs
   - Primary goal (with number)
   - Secondary goals
   - How to measure

3. AUDIENCE TARGETING
   - Segments to target
   - Exclusions
   - Personalization approach

4. CONTENT REQUIREMENTS
   - Email sequence (how many, what topics)
   - Landing pages needed
   - Supporting content

5. CHANNEL TACTICS
   - Email: [specific tactics]
   - Social: [if applicable]
   - Paid: [if applicable]
   - Other: [if applicable]

6. WEEK-BY-WEEK TIMELINE
   Week 1: [activities]
   Week 2: [activities]
   ...

7. A/B TESTING PLAN
   - What to test
   - How to measure winner

8. AUTOMATION FLOWS
   - Trigger conditions
   - Sequences
   - Exit criteria

9. TEAM RESPONSIBILITIES
   - Who does what
   - Approvals needed

Make it specific enough to hand off to execution.
"""
        
        response = await self.execute(task)
        return response.output
    
    async def competitive_analysis(
        self,
        our_product: str,
        competitors: List[str]
    ) -> str:
        """Analyze competitive positioning."""
        
        competitors_list = "\n".join(f"- {c}" for c in competitors)
        
        task = f"""Conduct a competitive marketing analysis.

OUR PRODUCT: {our_product}

COMPETITORS:
{competitors_list}

Analyze:

1. COMPETITIVE LANDSCAPE
   - Market overview
   - Key players and market share
   
2. COMPETITOR PROFILES
   For each competitor:
   - Positioning
   - Target audience
   - Key messages
   - Channels used
   - Strengths
   - Weaknesses

3. MESSAGING COMPARISON
   - How do competitors talk about the problem?
   - What benefits do they emphasize?
   - What's their tone/voice?

4. CHANNEL STRATEGY COMPARISON
   - Where are they present?
   - What content do they create?
   - Ad presence

5. OPPORTUNITIES
   - Gaps in competitor messaging
   - Underserved segments
   - Positioning opportunities

6. THREATS
   - Competitor advantages
   - Barriers to overcome

7. RECOMMENDATIONS
   - How to differentiate
   - Quick wins
   - Long-term positioning

Base this on typical patterns for this type of product/market.
"""
        
        response = await self.execute(task)
        return response.output
