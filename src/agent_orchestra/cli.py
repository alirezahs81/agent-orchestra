import asyncio

import typer
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown

from agent_orchestra.orchestrator import Orchestrator

app = typer.Typer(help="Agent Orchestra CLI")
console = Console()


@app.command()
def run(goal: str = typer.Argument(..., help="The goal for the agents to solve")):
    """Run the full multi-agent pipeline on a goal."""
    console.print(Panel(f"[bold]Goal:[/bold] {goal}", title="Agent Orchestra"))

    async def _run():
        orch = Orchestrator()
        result = await orch.run(goal)

        console.print(Panel(Markdown(result["plan"]), title="Plan", border_style="blue"))
        console.print(Panel(Markdown(result["research"]), title="Research", border_style="cyan"))
        console.print(Panel(Markdown(result["critique"]), title="Critique", border_style="yellow"))
        console.print(Panel(Markdown(result["final"]), title="Final Answer", border_style="green"))

    asyncio.run(_run())


if __name__ == "__main__":
    app()
