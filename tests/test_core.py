import os
import pytest
from eduroutine.core import TaskManager

@pytest.fixture
def manager(tmp_path):
    # Use a temporary file for testing
    test_db = tmp_path / "test_tasks.json"
    return TaskManager(storage_path=str(test_db))

def test_add_task_success(manager):
    # Requisito: Testar cenário de uso correto ("caminho feliz")
    task = manager.add_task("Estudar Matemática", "Capítulo 1", "Estudos", "2026-05-01")
    assert task['title'] == "Estudar Matemática"
    assert task['status'] == "pendente"
    assert len(manager.list_tasks()) == 1

def test_add_task_invalid_input(manager):
    # Requisito: Testar entrada inválida ou comportamento indevido
    with pytest.raises(ValueError, match="O título da tarefa não pode estar vazio."):
        manager.add_task("", "Descrição", "Categoria", "2026-05-01")

def test_complete_task(manager):
    # Requisito: Testar um caso limite ou variação funcional
    manager.add_task("Estudar Redação", "Escrever texto", "Estudos", "2026-05-01")
    task_id = manager.list_tasks()[0]['id']
    
    assert manager.complete_task(task_id) is True
    assert manager.list_tasks()[0]['status'] == "concluída"

def test_complete_non_existent_task(manager):
    # Requisito: Checar se a remoção/conclusão de um item inexistente é tratada
    assert manager.complete_task(999) is False

def test_remove_task(manager):
    manager.add_task("Remover esta tarefa", "...", "Teste", "2026-05-01")
    task_id = manager.list_tasks()[0]['id']
    assert manager.remove_task(task_id) is True
    assert len(manager.list_tasks()) == 0
