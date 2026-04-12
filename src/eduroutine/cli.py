import click
from tabulate import tabulate

from eduroutine.core import TaskManager

# Initialize the manager with a default storage path
manager = TaskManager()

@click.group()
@click.version_option(version="1.0.0")
def cli():
    """EduRoutine: Gerenciador de estudos CLI."""
    pass

@cli.command()
@click.option('--title', prompt='Título da tarefa', help='Título da tarefa de estudo.')
@click.option('--description', default='', help='Descrição da tarefa.')
@click.option(
    "--category",
    prompt="Categoria (Ex: Matemática, Redação)",
    help="Categoria do estudo.",
)
@click.option(
    "--due-date",
    prompt="Data de entrega (AAAA-MM-DD)",
    help="Data limite para conclusão.",
)
def add(title, description, category, due_date):
    """Adiciona uma nova tarefa de estudo."""
    try:
        task = manager.add_task(title, description, category, due_date)
        click.echo(f"✅ Tarefa '{task['title']}' adicionada com sucesso!")
    except ValueError as e:
        click.echo(f"❌ Erro: {e}")

@cli.command()
@click.option('--status', default=None, help='Filtrar por status (pendente/concluída).')
def list(status):
    """Lista todas as tarefas de estudo."""
    tasks = manager.list_tasks(status)
    if not tasks:
        click.echo("📭 Nenhuma tarefa encontrada.")
        return

    table = []
    for t in tasks:
        table.append([t['id'], t['title'], t['category'], t['due_date'], t['status']])
    
    headers = ["ID", "Título", "Categoria", "Entrega", "Status"]
    click.echo(tabulate(table, headers=headers, tablefmt="grid"))

@cli.command()
@click.argument('task_id', type=int)
def done(task_id):
    """Marca uma tarefa como concluída."""
    if manager.complete_task(task_id):
        click.echo(f"🎯 Parabéns! Tarefa {task_id} concluída!")
    else:
        click.echo(f"❌ Tarefa com ID {task_id} não encontrada.")

@cli.command()
@click.argument('task_id', type=int)
def remove(task_id):
    """Remove uma tarefa pelo ID."""
    if manager.remove_task(task_id):
        click.echo(f"🗑️ Tarefa {task_id} removida.")
    else:
        click.echo(f"❌ Tarefa com ID {task_id} não encontrada.")

def main():
    cli()

if __name__ == "__main__":
    main()
