"""Copywriter agent for content creation."""

from typing import Optional, Any, List
from pydantic import BaseModel, Field

from marketingcrew.agents.base import BaseAgent, AgentConfig, AgentResponse


class EmailContent(BaseModel):
    """Structured email content."""
    
    subject_line: str = Field(description="Email subject line")
    preview_text: str = Field(description="Preview text (preheader)")
    headline: str = Field(description="Main headline")
    body: str = Field(description="Email body content")
    cta_text: str = Field(description="Call-to-action button text")
    cta_url: str = Field(default="#", description="CTA link URL")
    
    
class EmailVariants(BaseModel):
    """Multiple email variants for A/B testing."""
    
    subject_lines: List[str] = Field(description="Subject line variants")
    emails: List[EmailContent] = Field(description="Full email variants")
    recommendations: str = Field(description="Testing recommendations")


class Copywriter(BaseAgent):
    """
    AI Copywriter agent specialized in marketing content.
    
    Creates compelling email copy, subject lines, CTAs, and other
    marketing content optimized for engagement and conversion.
    """
    
    def _get_config(self) -> AgentConfig:
        return AgentConfig(
            name="Maya",
            role="Senior Marketing Copywriter",
            goal="Create compelling, conversion-focused marketing content that resonates with the target audience and drives action",
            backstory="""Maya is a seasoned marketing copywriter with 10+ years of experience 
at top agencies and tech companies. She's written for brands like Airbnb, Stripe, and Notion.

Her specialties include:
- Email marketing (welcome series, nurture campaigns, re-engagement)
- Conversion copywriting (landing pages, CTAs, subject lines)
- Brand voice development and consistency
- A/B testing and optimization

Maya believes in the power of empathy-driven copy - understanding the customer's 
pain points, desires, and language. She writes like a human, not a marketer.

Her mantras: "Clear beats clever", "Benefits over features", "One CTA per email"."""
        )
        
    async def write_email(
        self,
        goal: str,
        audience: str,
        tone: str = "professional yet friendly",
        context: Optional[dict] = None
    ) -> EmailContent:
        """Write a single email."""
        
        task = f"""Write a marketing email with the following requirements:

GOAL: {goal}
TARGET AUDIENCE: {audience}
TONE: {tone}

Provide the email in this exact format:
SUBJECT: [subject line]
PREVIEW: [preview text, 40-90 chars]
HEADLINE: [main headline]
BODY:
[email body - use short paragraphs, be conversational]
CTA: [call-to-action button text]

Remember:
- Subject line: 40-60 chars, create curiosity or urgency
- Preview text: Complement the subject, don't repeat it
- Body: Short paragraphs, scannable, focus on benefits
- CTA: Action-oriented, specific (not just "Click here")
"""
        
        response = await self.execute(task, context)
        
        # Parse response into structured format
        return self._parse_email(response.output)
    
    async def write_email_variants(
        self,
        goal: str,
        audience: str,
        num_variants: int = 3,
        tone: str = "professional yet friendly"
    ) -> EmailVariants:
        """Generate multiple email variants for A/B testing."""
        
        task = f"""Create {num_variants} distinct email variants for A/B testing.

GOAL: {goal}
TARGET AUDIENCE: {audience}
TONE: {tone}

For each variant, try a different approach:
1. Emotional appeal (connect with feelings)
2. Logical appeal (focus on facts/benefits)  
3. Urgency/scarcity (time-limited, exclusive)

For each variant provide:
VARIANT [N]:
SUBJECT: [subject line]
PREVIEW: [preview text]
HEADLINE: [headline]
BODY: [body]
CTA: [cta]

Also provide 5 additional subject line variants to test.

End with testing recommendations.
"""
        
        response = await self.execute(task)
        return self._parse_variants(response.output, num_variants)
    
    async def write_subject_lines(
        self,
        email_topic: str,
        num_variants: int = 5,
        style: Optional[str] = None
    ) -> List[str]:
        """Generate subject line variants."""
        
        style_instruction = f"\nSTYLE: {style}" if style else ""
        
        task = f"""Generate {num_variants} email subject line variants.

TOPIC: {email_topic}{style_instruction}

Create diverse subject lines using different techniques:
- Question format
- Number/list format  
- Curiosity gap
- Personalization [First Name]
- Urgency/FOMO
- Benefit-focused
- Story/narrative

Rules:
- 40-60 characters ideal
- No spam trigger words (FREE!!!, Act Now, etc.)
- Mobile-friendly (front-load important words)

Output format:
1. [subject line] - [technique used]
2. [subject line] - [technique used]
...
"""
        
        response = await self.execute(task)
        return self._parse_subject_lines(response.output)
    
    async def improve_copy(self, original: str, feedback: str) -> str:
        """Improve existing copy based on feedback."""
        
        task = f"""Improve this marketing copy based on the feedback.

ORIGINAL COPY:
{original}

FEEDBACK:
{feedback}

Provide the improved version, then explain what you changed and why.
"""
        
        response = await self.execute(task)
        return response.output
    
    def _parse_email(self, text: str) -> EmailContent:
        """Parse LLM response into EmailContent."""
        # Simple parsing - can be made more robust
        lines = text.strip().split("\n")
        
        email = EmailContent(
            subject_line="",
            preview_text="",
            headline="",
            body="",
            cta_text=""
        )
        
        current_section = None
        body_lines = []
        
        for line in lines:
            line = line.strip()
            if line.startswith("SUBJECT:"):
                email.subject_line = line.replace("SUBJECT:", "").strip()
            elif line.startswith("PREVIEW:"):
                email.preview_text = line.replace("PREVIEW:", "").strip()
            elif line.startswith("HEADLINE:"):
                email.headline = line.replace("HEADLINE:", "").strip()
            elif line.startswith("BODY:"):
                current_section = "body"
            elif line.startswith("CTA:"):
                current_section = "cta"
                email.cta_text = line.replace("CTA:", "").strip()
            elif current_section == "body" and line:
                body_lines.append(line)
                
        email.body = "\n\n".join(body_lines)
        return email
    
    def _parse_variants(self, text: str, num_variants: int) -> EmailVariants:
        """Parse multiple variants from LLM response."""
        # Simplified parsing
        return EmailVariants(
            subject_lines=[],
            emails=[],
            recommendations=text
        )
    
    def _parse_subject_lines(self, text: str) -> List[str]:
        """Parse subject lines from LLM response."""
        lines = []
        for line in text.strip().split("\n"):
            line = line.strip()
            if line and line[0].isdigit() and "." in line:
                # Extract subject line before the dash explanation
                parts = line.split(".", 1)
                if len(parts) > 1:
                    subject = parts[1].split(" - ")[0].strip()
                    lines.append(subject)
        return lines if lines else [text]  # Fallback to full text
