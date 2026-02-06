"""Analyst agent for data analysis and insights."""

from typing import Optional, List
from pydantic import BaseModel, Field

from marketingcrew.agents.base import BaseAgent, AgentConfig


class SegmentDefinition(BaseModel):
    """Customer segment definition."""
    
    name: str = Field(description="Segment name")
    description: str = Field(description="Segment description")
    criteria: str = Field(description="Selection criteria/SQL")
    size_estimate: str = Field(description="Estimated size")
    recommended_approach: str = Field(description="How to engage this segment")


class Analyst(BaseAgent):
    """
    AI Analyst agent for marketing data analysis.
    
    Performs customer segmentation, analyzes campaign performance,
    generates insights, and creates data-driven recommendations.
    """
    
    def _get_config(self) -> AgentConfig:
        return AgentConfig(
            name="Sam",
            role="Marketing Data Analyst",
            goal="Transform marketing data into actionable insights that drive better decisions and campaign performance",
            backstory="""Sam is a data-driven marketing analyst with deep expertise in 
customer analytics, segmentation, and campaign optimization.

Background:
- 8 years in marketing analytics at tech companies
- Former data scientist turned marketing specialist
- Expert in SQL, Python, and marketing platforms
- Certified in Google Analytics, Salesforce Marketing Cloud

Expertise:
- Customer segmentation (RFM, behavioral, predictive)
- Campaign performance analysis and attribution
- A/B test design and statistical analysis
- Marketing mix modeling
- Cohort analysis and LTV prediction
- Data visualization and reporting

Sam believes data should tell a story. Numbers without context are meaningless.
Every analysis should end with "so what?" - clear recommendations for action.

Favorite tools: SQL for segmentation, Python for modeling, clear visualizations for stakeholders."""
        )
    
    async def create_segments(
        self,
        data_description: str,
        business_goal: str,
        num_segments: int = 4
    ) -> str:
        """Create customer segments based on business goals."""
        
        task = f"""Create customer segmentation strategy.

DATA AVAILABLE: {data_description}
BUSINESS GOAL: {business_goal}
NUMBER OF SEGMENTS: {num_segments}

Provide:

1. SEGMENTATION APPROACH
   - Methodology (RFM, behavioral, etc.)
   - Variables to use
   - Rationale

2. SEGMENT DEFINITIONS
   For each segment:
   
   SEGMENT [N]: [Name]
   - Description: Who are they?
   - Criteria: How to identify them
   - SQL Query: (if applicable)
   ```sql
   SELECT * FROM customers WHERE [conditions]
   ```
   - Estimated Size: X% of base
   - Value: High/Medium/Low
   - Engagement Strategy: How to approach them
   - Content Themes: What resonates

3. PRIORITIZATION MATRIX
   - Which segments to focus on first
   - Why
   - Expected impact

4. DATA REQUIREMENTS
   - What data is needed
   - Data quality considerations
   - Gaps to address

5. MEASUREMENT
   - How to track segment performance
   - Key metrics per segment
   - Refresh frequency

Make the SQL/criteria specific enough to implement.
"""
        
        response = await self.execute(task)
        return response.output
    
    async def analyze_performance(
        self,
        campaign_data: str,
        goals: str
    ) -> str:
        """Analyze campaign performance and provide insights."""
        
        task = f"""Analyze this campaign performance data.

CAMPAIGN DATA:
{campaign_data}

GOALS WERE:
{goals}

Provide comprehensive analysis:

1. PERFORMANCE SUMMARY
   - Goal vs. Actual comparison
   - Key metrics overview
   - Overall assessment (Exceeded/Met/Missed)

2. DETAILED METRICS ANALYSIS
   - Open rates (vs. benchmark)
   - Click rates (vs. benchmark)
   - Conversion rates
   - Revenue/ROI if available

3. WHAT WORKED
   - Top performing elements
   - Successful tactics
   - Audience segments that performed best

4. WHAT DIDN'T WORK
   - Underperforming elements
   - Missed opportunities
   - Problem areas

5. INSIGHTS
   - Key learnings
   - Surprising findings
   - Patterns identified

6. RECOMMENDATIONS
   - Immediate actions
   - Next campaign improvements
   - Testing ideas

7. BENCHMARKING
   - How does this compare to industry?
   - Historical comparison

Use specific numbers and percentages. Be honest about failures.
"""
        
        response = await self.execute(task)
        return response.output
    
    async def design_ab_test(
        self,
        hypothesis: str,
        element_to_test: str,
        audience_size: Optional[int] = None
    ) -> str:
        """Design an A/B test with statistical rigor."""
        
        size_info = f"\nAUDIENCE SIZE: {audience_size:,}" if audience_size else ""
        
        task = f"""Design a rigorous A/B test.

HYPOTHESIS: {hypothesis}
ELEMENT TO TEST: {element_to_test}{size_info}

Create test plan:

1. TEST OVERVIEW
   - Hypothesis (H0 and H1)
   - What we're testing
   - Expected impact

2. TEST DESIGN
   - Control (A): Description
   - Variant (B): Description
   - Additional variants if needed

3. SAMPLE SIZE CALCULATION
   - Minimum detectable effect
   - Statistical significance level (typically 95%)
   - Power (typically 80%)
   - Required sample size per variant
   - Test duration estimate

4. RANDOMIZATION
   - How to split traffic/audience
   - Ensuring clean separation
   - Avoiding contamination

5. SUCCESS METRICS
   - Primary metric
   - Secondary metrics
   - Guardrail metrics (what shouldn't decrease)

6. ANALYSIS PLAN
   - When to check results
   - How to determine winner
   - What statistical test to use

7. RISKS & MITIGATIONS
   - What could invalidate results
   - How to avoid common pitfalls

8. NEXT STEPS BASED ON RESULTS
   - If A wins: [action]
   - If B wins: [action]
   - If no winner: [action]

Make it statistically sound and practically implementable.
"""
        
        response = await self.execute(task)
        return response.output
    
    async def generate_sql(
        self,
        request: str,
        schema: Optional[str] = None
    ) -> str:
        """Generate SQL for data extraction or segmentation."""
        
        schema_section = f"\nDATA SCHEMA:\n{schema}" if schema else """
Assume standard marketing data model:
- customers (id, email, created_at, first_purchase_date)
- orders (id, customer_id, order_date, total_amount)
- email_events (id, customer_id, email_id, event_type, timestamp)
- campaigns (id, name, type, send_date)
"""
        
        task = f"""Generate SQL for this request.

REQUEST: {request}
{schema_section}

Provide:

1. SQL QUERY
```sql
[Your query here]
```

2. EXPLANATION
   - What the query does
   - Key logic explained
   - Assumptions made

3. VARIATIONS
   - Alternative approaches
   - Performance considerations
   - How to modify for different needs

4. VALIDATION
   - How to verify results are correct
   - Edge cases to check

Write clean, readable SQL with comments.
"""
        
        response = await self.execute(task)
        return response.output
    
    async def calculate_metrics(
        self,
        metric_request: str,
        available_data: str
    ) -> str:
        """Calculate or define marketing metrics."""
        
        task = f"""Help calculate/define this marketing metric.

REQUEST: {metric_request}
AVAILABLE DATA: {available_data}

Provide:

1. METRIC DEFINITION
   - Formula
   - What it measures
   - Why it matters

2. CALCULATION
   - Step-by-step calculation
   - SQL if applicable
   - Example with numbers

3. BENCHMARKS
   - Industry benchmarks
   - What's good/bad

4. RELATED METRICS
   - Other metrics to track alongside
   - How they relate

5. CAVEATS
   - Limitations
   - When this metric can be misleading
   - How to interpret correctly
"""
        
        response = await self.execute(task)
        return response.output
