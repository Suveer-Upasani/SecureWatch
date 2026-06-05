from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from datetime import datetime

console = Console()

class AlertSystem:
    @staticmethod
    def trigger_critical_alert(finding: dict):
        """Prints a high-visibility terminal alert card when a secret is exposed."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        table = Table(show_header=False, box=None, padding=(0, 1))
        table.add_row("[bold white]File:[/bold white]", f"[bold yellow]{finding['file']}[/bold yellow]")
        table.add_row("[bold white]Detector:[/bold white]", f"[bold magenta]{finding['detector']}[/bold magenta]")
        table.add_row("[bold white]Verified:[/bold white]", f"[bold red]{finding['verified']}[/bold red]")
        table.add_row("[bold white]Timestamp:[/bold white]", f"[cyan]{timestamp}[/cyan]")
        table.add_row("[bold white]Snippet:[/bold white]", f"[dim]{finding['raw_line'][:50]}...[/dim]")

        panel = Panel(
            table,
            title="[bold red]🚨 SECUREWATCH ALERT: SECRET DETECTED[/bold red]",
            border_style="red",
            expand=False
        )
        console.print("\n")
        console.print(panel)

    @staticmethod
    def log_success(file_name: str):
        """Subtle validation alert showing everything is safe."""
        timestamp = datetime.now().strftime("%H:%M:%S")
        console.print(f"[green]✔ [{timestamp}] Clean check:[/green] [dim]{file_name}[/dim]")
