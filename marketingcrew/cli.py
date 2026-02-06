"""Command-line interface for MarketingCrew."""

import typer
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from typing import Optional

app = typer.Typer(
    name="marketingcrew",
    help="🚀 AI-powered marketing automation with multiple agents",
    add_completion=False
)
console = Console()


@app.command()
def run(
    task: str = typer.Argument(..., help="Marketing task to accomplish"),
    model: Optional[str] = typer.Option(
        None, "--model", "-m",
        help="LLM model to use (default: deepseek-r1 free via OpenRouter)"
    ),
    audience: Optional[str] = typer.Option(
        None, "--audience", "-a",
        help="Target audience for the campaign"
    ),
    tone: Optional[str] = typer.Option(
        "professional yet friendly", "--tone", "-t",
        help="Tone of voice for content"
    ),
    output: Optional[str] = typer.Option(
        None, "--output", "-o",
        help="Save output to file"
    )
):
    """
    Run a marketing task with the AI crew.
    
    Examples:
    
        mcrew run "Create a welcome email series"
        
        mcrew run "Re-engagement campaign for inactive users" -a "Users inactive 30+ days"
        
        mcrew run "Product launch campaign" --tone "exciting and bold"
    """
    from marketingcrew import Crew
    
    console.print(Panel.fit(
        "[bold green]🚀 MarketingCrew[/bold green]\n"
        f"Task: {task[:80]}{'...' if len(task) > 80 else ''}",
        border_style="green"
    ))
    
    try:
        crew = Crew(llm=model, verbose=True)
        result = crew.run(task, audience=audience, tone=tone)
        
        # Display results
        console.print("\n" + "="*60)
        console.print("[bold green]📊 RESULTS[/bold green]\n")
        
        if result.strategy:
            console.print("[bold]📋 Strategy:[/bold]")
            console.print(Markdown(result.strategy))
            console.print()
        
        if result.emails:
            console.print("[bold]📧 Email Content:[/bold]")
            for i, email in enumerate(result.emails, 1):
                console.print(f"\n[cyan]Email {i}:[/cyan]")
                console.print(f"  Subject: {email.subject_line}")
                console.print(f"  Preview: {email.preview_text}")
                console.print(f"  Headline: {email.headline}")
                console.print(f"  CTA: {email.cta_text}")
                console.print(f"\n  Body:\n{email.body}")
        
        if result.subject_lines:
            console.print("\n[bold]✉️  Subject Line Variants:[/bold]")
            for i, subject in enumerate(result.subject_lines, 1):
                console.print(f"  {i}. {subject}")
        
        if result.segments:
            console.print("\n[bold]👥 Segments:[/bold]")
            console.print(Markdown(result.segments))
        
        # Save to file if requested
        if output:
            with open(output, "w") as f:
                f.write(f"# MarketingCrew Output\n\n")
                f.write(f"## Task\n{task}\n\n")
                if result.strategy:
                    f.write(f"## Strategy\n{result.strategy}\n\n")
                if result.emails:
                    f.write(f"## Emails\n")
                    for email in result.emails:
                        f.write(f"Subject: {email.subject_line}\n")
                        f.write(f"Body:\n{email.body}\n\n")
                if result.subject_lines:
                    f.write(f"## Subject Lines\n")
                    for s in result.subject_lines:
                        f.write(f"- {s}\n")
            console.print(f"\n[green]✅ Output saved to {output}[/green]")
            
    except Exception as e:
        console.print(f"[red]❌ Error: {e}[/red]")
        raise typer.Exit(1)


@app.command()
def email(
    goal: str = typer.Argument(..., help="Email goal/purpose"),
    audience: str = typer.Option("target customers", "--audience", "-a"),
    tone: str = typer.Option("professional yet friendly", "--tone", "-t"),
    variants: int = typer.Option(3, "--variants", "-v", help="Number of variants")
):
    """
    Generate email content with variants.
    
    Example:
        mcrew email "Re-engage inactive users" -a "Users inactive 30 days" -v 3
    """
    from marketingcrew import Crew
    
    console.print(f"[bold green]✍️  Generating {variants} email variant(s)...[/bold green]\n")
    
    crew = Crew(verbose=False)
    import asyncio
    result = asyncio.run(
        crew.copywriter.write_email(goal=goal, audience=audience, tone=tone)
    )
    
    console.print(f"[cyan]Subject:[/cyan] {result.subject_line}")
    console.print(f"[cyan]Preview:[/cyan] {result.preview_text}")
    console.print(f"[cyan]Headline:[/cyan] {result.headline}")
    console.print(f"[cyan]CTA:[/cyan] {result.cta_text}")
    console.print(f"\n[cyan]Body:[/cyan]\n{result.body}")


@app.command()
def subjects(
    topic: str = typer.Argument(..., help="Email topic"),
    count: int = typer.Option(5, "--count", "-n", help="Number of variants")
):
    """
    Generate subject line variants for A/B testing.
    
    Example:
        mcrew subjects "Black Friday sale announcement" -n 10
    """
    from marketingcrew import Crew
    import asyncio
    
    console.print(f"[bold green]✉️  Generating {count} subject lines...[/bold green]\n")
    
    crew = Crew(verbose=False)
    subjects = asyncio.run(
        crew.copywriter.write_subject_lines(topic, num_variants=count)
    )
    
    console.print("[bold]Subject Line Variants:[/bold]")
    for i, subject in enumerate(subjects, 1):
        console.print(f"  {i}. {subject}")


@app.command()
def segment(
    goal: str = typer.Argument(..., help="Segmentation goal"),
    data: str = typer.Option(
        "customer data with email, purchase history, engagement metrics",
        "--data", "-d",
        help="Description of available data"
    ),
    count: int = typer.Option(4, "--count", "-n", help="Number of segments")
):
    """
    Create customer segments.
    
    Example:
        mcrew segment "Find high-value customers likely to churn" -n 4
    """
    from marketingcrew import Crew
    import asyncio
    
    console.print(f"[bold green]👥 Creating {count} segments...[/bold green]\n")
    
    crew = Crew(verbose=False)
    result = asyncio.run(
        crew.analyst.create_segments(data, goal, count)
    )
    
    console.print(Markdown(result))


@app.command()
def strategy(
    goal: str = typer.Argument(..., help="Business/marketing goal"),
    product: str = typer.Option(
        "the product/service",
        "--product", "-p",
        help="Product or service description"
    )
):
    """
    Create a marketing strategy.
    
    Example:
        mcrew strategy "Increase trial-to-paid conversion by 20%" -p "B2B SaaS product"
    """
    from marketingcrew import Crew
    import asyncio
    
    console.print("[bold green]🧠 Developing strategy...[/bold green]\n")
    
    crew = Crew(verbose=False)
    result = asyncio.run(
        crew.strategist.create_strategy(goal, product)
    )
    
    console.print(Markdown(result))


@app.command()
def agents():
    """List available agents and their capabilities."""
    console.print(Panel.fit(
        "[bold green]🤖 MarketingCrew Agents[/bold green]",
        border_style="green"
    ))
    
    agents_info = [
        ("Alex", "Strategist", "Campaign planning, audience definition, competitive analysis"),
        ("Maya", "Copywriter", "Email content, subject lines, CTAs, A/B variants"),
        ("Sam", "Analyst", "Segmentation, SQL queries, performance analysis, A/B test design"),
    ]
    
    for name, role, capabilities in agents_info:
        console.print(f"\n[bold cyan]{name}[/bold cyan] - {role}")
        console.print(f"  {capabilities}")


@app.command()
def version():
    """Show version information."""
    from marketingcrew import __version__
    console.print(f"MarketingCrew v{__version__}")


if __name__ == "__main__":
    app()
