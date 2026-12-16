import asyncio
import logging

import typer
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel

from agent_orchestra.orchestrator import Orchestrator

app = typer.Typer(add_completion=False, help="Agent Orchestra — multi-agent LLM CLI")
console = Console()


@app.command()
def run(
    goal: str = typer.Argument(..., help="The goal for the agents to solve"),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="Enable debug logging"),
    no_eval: bool = typer.Option(False, "--no-eval", help="Disable evaluation"),
    llm_judge: bool = typer.Option(
        False,
        "--llm-judge",
        help="Use LLM-as-judge evaluation (hybrid). Better with a real LLM API key.",
    ),
) -> None:
    """Run the full multi-agent pipeline on a goal."""
    if verbose:
        logging.basicConfig(level=logging.DEBUG)
    else:
        logging.basicConfig(level=logging.WARNING)

    console.print(Panel(f"[bold]Goal:[/bold] {goal}", title="Agent Orchestra", border_style="magenta"))

    async def _run() -> None:
        orch = Orchestrator()
        result = await orch.run(goal, evaluate=not no_eval, use_llm_judge=llm_judge)

        console.print(Panel(Markdown(result["plan"]), title="Plan", border_style="blue"))
        console.print(Panel(Markdown(result["research"]), title="Research", border_style="cyan"))
        console.print(Panel(Markdown(result["critique"]), title="Critique", border_style="yellow"))
        console.print(Panel(Markdown(result["final"]), title="Final Answer", border_style="green"))

        if result.get("summary"):
            console.print(Panel(Markdown(result["summary"]), title="Summary", border_style="bright_magenta"))

        if "evaluation" in result:
            ev = result["evaluation"]
            notes = "\n".join(f"- {n}" for n in ev["notes"])
            console.print(
                Panel(
                    f"**Score:** {ev['score']}  |  **Method:** {ev.get('method', 'heuristic')}\n\n{notes}",
                    title="Evaluation",
                    border_style="white",
                )
            )

    asyncio.run(_run())


if __name__ == "__main__":
    app()
