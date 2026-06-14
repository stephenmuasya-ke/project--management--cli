import argparse
from rich.console import Console
from rich.table import Table
import storage_manager
import models

console = Console()

def handle_add_user(args):
    users = storage_manager.get_users()
    if args.name in users:
        console.print(f"[bold red]Error:[/bold red] User '{args.name}' already exists.")
        return
    
    users[args.name] = models.User(username=args.name, role=args.role)
    storage_manager.save_users(users)
    console.print(f"[bold green]Success:[/bold green] {args.role} '{args.name}' registered.")

def handle_add_project(args):
    users = storage_manager.get_users()
    if args.user not in users:
        console.print(f"[bold red]Error:[/bold red] User '{args.user}' not found.")
        return
    
    project = models.Project(title=args.title, description=args.desc or "")
    users[args.user].add_project(project)
    storage_manager.save_users(users)
    console.print(f"[bold green]Success:[/bold green] Assignment/Project '{args.title}' assigned to '{args.user}'.")

def handle_add_task(args):
    users = storage_manager.get_users()
    project_found = False

    for user in users.values():
        for proj in user.projects:
            if proj.title.lower() == args.project.lower():
                task = models.Task(title=args.title, description=args.desc or "")
                proj.add_task(task)
                project_found = True
                break
        if project_found:
            break

    if project_found:
        storage_manager.save_users(users)
        console.print(f"[bold green]Success:[/bold green] Task '{args.title}' added to project '{args.project}'.")
    else:
        console.print(f"[bold red]Error:[/bold red] Project '{args.project}' not found.")

def handle_complete_task(args):
    users = storage_manager.get_users()
    task_found = False

    for user in users.values():
        for proj in user.projects:
            for task in proj.tasks:
                if task.id == args.task_id:
                    task.mark_complete()
                    task_found = True
                    break
            if task_found:
                break
        if task_found:
            break

    if task_found:
        storage_manager.save_users(users)
        console.print(f"[bold green]Success:[/bold green] Task {args.task_id} marked complete!")
    else:
        console.print(f"[bold red]Error:[/bold red] Task ID '{args.task_id}' not found.")

def handle_list(args):
    users = storage_manager.get_users()
    
    if not users:
        console.print("[yellow]No Moringa users found in storage.[/yellow]")
        return

    table = Table(title="Moringa School Project & Assignment Tracker")
    table.add_column("Name (Role)", style="cyan")
    table.add_column("Assignment / Project", style="magenta")
    table.add_column("Task ID", style="dim")
    table.add_column("Requirement / Task", style="green")
    table.add_column("Status", style="bold")

    for username, user in users.items():
        user_label = f"{username} ({user.role})"
        if not user.projects:
            table.add_row(user_label, "[italic dim]No Assignments[/italic dim]", "-", "-", "-")
        for proj in user.projects:
            if not proj.tasks:
                table.add_row(user_label, proj.title, "[italic dim]No Tasks[/italic dim]", "-", "-")
            for task in proj.tasks:
                status = "[green]✓ Submitted / Done[/green]" if task.completed else "[yellow]⟳ Pending[/yellow]"
                table.add_row(user_label, proj.title, task.id, task.title, status)

    console.print(table)

def main():
    parser = argparse.ArgumentParser(description="Moringa Core CLI Application")
    subparsers = parser.add_subparsers(dest="command", help="Commands")

    p_add_user = subparsers.add_parser("add-user")
    p_add_user.add_argument("--name", required=True)
    p_add_user.add_argument("--role", required=True, choices=["TM", "Student"])

    p_add_project = subparsers.add_parser("add-project")
    p_add_project.add_argument("--user", required=True)
    p_add_project.add_argument("--title", required=True)
    p_add_project.add_argument("--desc")

    p_add_task = subparsers.add_parser("add-task")
    p_add_task.add_argument("--project", required=True)
    p_add_task.add_argument("--title", required=True)
    p_add_task.add_argument("--desc")

    p_complete_task = subparsers.add_parser("complete-task")
    p_complete_task.add_argument("--task-id", required=True)

    subparsers.add_parser("list")

    args = parser.parse_args()

    if args.command == "add-user":
        handle_add_user(args)
    elif args.command == "add-project":
        handle_add_project(args)
    elif args.command == "add-task":
        handle_add_task(args)
    elif args.command == "complete-task":
        handle_complete_task(args)
    elif args.command == "list":
        handle_list(args)
    else:
        parser.print_help()