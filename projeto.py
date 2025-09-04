import json            # 1) para salvar/carregar as tarefas em arquivo
import os              # 2) para limpar a tela (opcional, visual)
from typing import List, Dict  # 3) tipos (opcional, ajuda a documentar)

ARQUIVO = "tarefas.json"  # 4) nome do arquivo de dados

# 5) carrega as tarefas do disco; se não existir, retorna lista vazia
def carregar_tarefas() -> List[Dict]:
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)  # 6) converte JSON -> lista de dicionários
    except FileNotFoundError:
        return []               # 7) primeira execução: sem arquivo ainda
    except json.JSONDecodeError:
        print(" Arquivo corrompido. Começando com lista vazia.")
        return []

# 8) salva a lista de tarefas no arquivo (persistência)
def salvar_tarefas(tarefas: List[Dict]) -> None:
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(tarefas, f, ensure_ascii=False, indent=2)  # 9) bonito/indentado

# 10) limpa a tela para visual mais limpo (Windows/Linux/Mac)
def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

# 11) exibe o menu principal
def mostrar_menu():
    print("  Gerenciador de Tarefas\n")
    print("1. Adicionar tarefa")
    print("2. Listar tarefas")
    print("3. Alternar status (pendente/concluída)")
    print("4. Remover tarefa")
    print("5. Sair\n")

# 12) adiciona uma nova tarefa à lista
def adicionar_tarefa(tarefas: List[Dict]) -> None:
    limpar_tela()
    print(" Adicionar tarefa\n")
    titulo = input("Título: ").strip()
    if not titulo:                           # 13) validação simples
        print(" Título não pode ser vazio.")
        input("\nENTER para continuar...")
        return
    tarefa = {"titulo": titulo, "concluida": False}  # 14) dicionário da tarefa
    tarefas.append(tarefa)                   # 15) adiciona na lista
    salvar_tarefas(tarefas)                  # 16) persiste no disco
    print("✅ Tarefa adicionada!")
    input("\nENTER para continuar...")

# 17) mostra todas as tarefas com índice
def listar_tarefas(tarefas: List[Dict]) -> None:
    limpar_tela()
    print(" Suas tarefas\n")
    if not tarefas:
        print("— Nenhuma tarefa ainda —")
    else:
        for i, t in enumerate(tarefas, start=1):
            status = "✅" if t["concluida"] else "⏳"
            print(f"{i}. {status} {t['titulo']}")
    input("\nENTER para continuar...")

#18) alterna pendente
def alterar_status(tarefas: list[dict]) -> None:
    listar_tarefas(tarefas) #19) reaproveita a função para exibir
    if not tarefas:
        return
    try:
        idx = int(input("numero de tarefas para alterar"))
        if not (1 <= idx <= len(tarefas)):   # 20) valida índice
            print(" Índice inválido.")
        else: 
            t = tarefas[idx - 1]
            t["concluida"] = not t["concluida"]  # 21) inverte o booleano
            salvar_tarefas(tarefas)              # 22) salva
            print(" Status atualizado!")
    except ValueError:
        print(" Digite um número inteiro.")
    input("\nENTER para continuar...")

# 23) remove uma tarefa pelo seu indice
def remover_tarefa(tarefas: list[dict]) -> None:
    listar_tarefas(tarefas)
    if not tarefas:
        return
    try:
        idx = int(input("numeros de tarefas para remover"))
        if not ( 1 <= idx <= len(tarefas)):
            print(" Índice inválido.")
        else:
            removida = tarefas.pop(idx - 1)  # 24) remove e guarda
            salvar_tarefas(tarefas)
            print(f" Removida: {removida['titulo']}")
    except ValueError:
        print(" Digite um número inteiro.")
    input("\nENTER para continuar...")

# 25) laço principal do programa
def main():
    tarefas = carregar_tarefas()  # 26) tenta recuperar do disco
    while True:
        limpar_tela()
        mostrar_menu()
        opcao = input("Escolha uma opção (1-5): ").strip()

        if   opcao == "1": adicionar_tarefa(tarefas)
        elif opcao == "2": listar_tarefas(tarefas)
        elif opcao == "3": alterar_status(tarefas)
        elif opcao == "4": remover_tarefa(tarefas)
        elif opcao == "5":
            limpar_tela()
            print("Até a próxima!")
            break
        else:
            print("Opção inválida.")
            input("\nENTER para continuar...")

# 27) executa apenas se for o arquivo principal
if __name__ == "__main__":
    main()

