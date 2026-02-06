# 🚀 MarketingCrew

**Open source AI-powered marketing automation.** Multi-agent system for email campaigns, content generation, and audience segmentation.

[![PyPI version](https://badge.fury.io/py/marketingcrew.svg)](https://badge.fury.io/py/marketingcrew)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

---

## 🤖 What is MarketingCrew?

MarketingCrew is an open-source alternative to expensive marketing automation platforms like Salesforce Marketing Cloud, HubSpot, and Mailchimp. It uses **AI agents** that work together to plan, create, and optimize your marketing campaigns.

```python
from marketingcrew import Crew

crew = Crew()
result = crew.run("""
    Create a re-engagement email campaign for users 
    who haven't opened emails in 30 days.
    Goal: 10% reactivation rate
""")

print(result.emails)        # Generated email content
print(result.subject_lines) # A/B test variants
print(result.strategy)      # Campaign plan
```

## ✨ Features

- **🧠 AI Agents** — Strategist, Copywriter, Analyst, Designer work together
- **📧 Email Campaigns** — Generate, test, and optimize email content
- **🎯 Audience Segmentation** — AI-powered customer segmentation
- **📊 Analytics** — Performance insights and recommendations
- **🔄 Automation** — Build marketing workflows and journeys
- **💸 Free LLMs** — Works with DeepSeek, Qwen, Llama (no OpenAI required)
- **🔌 Integrations** — SendGrid, Resend, and more coming

## 🚀 Quick Start

### Installation

```bash
pip install marketingcrew
```

### Set up your LLM

MarketingCrew works with any OpenAI-compatible API. We recommend [OpenRouter](https://openrouter.ai) for access to free models:

```bash
export OPENROUTER_API_KEY="your-key-here"
```

### Run your first campaign

```bash
mcrew run "Create a welcome email series for new subscribers"
```

Or use Python:

```python
from marketingcrew import Crew, Strategist, Copywriter

crew = Crew(
    agents=[Strategist(), Copywriter()],
    llm="openrouter/deepseek/deepseek-r1-0528:free"  # Free!
)

result = crew.run("Create a Black Friday promotional campaign")
print(result)
```

## 🤖 Agents

| Agent | Role | What it does |
|-------|------|--------------|
| **Strategist** | Campaign Planner | Defines goals, audiences, channels, timing |
| **Copywriter** | Content Creator | Writes emails, subject lines, CTAs |
| **Analyst** | Data Scientist | Segments audiences, analyzes performance |
| **Designer** | Visual Creator | Email templates, image prompts |
| **Scheduler** | Automation | Send times, triggers, journeys |

## 📚 Examples

### Email Campaign

```python
from marketingcrew import Crew

result = Crew().email_campaign(
    goal="Increase trial-to-paid conversion",
    audience="Trial users who signed up 7+ days ago",
    tone="Helpful, not pushy"
)
```

### A/B Testing

```python
result = Crew().ab_test(
    subject="Your trial is ending soon",
    variants=5,  # Generate 5 subject line variants
    optimize_for="open_rate"
)
```

### Audience Segmentation

```python
segments = Crew().segment(
    data="path/to/customers.csv",
    goal="Find high-value customers likely to churn"
)
```

## 🔧 Configuration

Create a `.marketingcrew.yaml` or set environment variables:

```yaml
llm:
  provider: openrouter
  model: deepseek/deepseek-r1-0528:free
  
integrations:
  email:
    provider: resend
    api_key: ${RESEND_API_KEY}
```

## 🤝 Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

```bash
git clone https://github.com/kollaakhil/marketingcrew
cd marketingcrew
pip install -e ".[dev]"
pytest
```

## 📜 License

MIT License - use it however you want.

## 🙏 Acknowledgments

Built with [LangGraph](https://github.com/langchain-ai/langgraph), inspired by [CrewAI](https://github.com/joaomdmoura/crewAI).

---

**Star ⭐ this repo if you find it useful!**
