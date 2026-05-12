#!/usr/bin/env python3
# Tentativa 2 - Script com menu e confirmação para limpar screenshots no Fedora

from pathlib import Path
import shutil
import subprocess
import sys


PASTAS_PADRAO = [
    Path.home() / "Pictures" / "Screenshots",
    Path.home() / "Pictures" / "Capturas de tela",
    Path.home() / "Imagens" / "Screenshots",
    Path.home() / "Imagens" / "Capturas de tela",
]


def encontrar_pasta_screenshots() -> Path | None:
    for pasta in PASTAS_PADRAO:
        if pasta.exists() and pasta.is_dir():
            return pasta
    return None


def mover_para_lixeira(caminho: Path) -> None:
    subprocess.run(
        ["gio", "trash", str(caminho)],
        check=True,
    )


def apagar_permanente(caminho: Path) -> None:
    if caminho.is_dir():
        shutil.rmtree(caminho)
    else:
        caminho.unlink()


def listar_itens(pasta: Path) -> list[Path]:
    itens = list(pasta.iterdir())

    if not itens:
        print(f"\nA pasta está vazia: {pasta}")
        return []

    print(f"\nPasta encontrada: {pasta}")
    print(f"Itens encontrados: {len(itens)}")
    print()

    for item in itens:
        print(f"- {item.name}")

    return itens


def confirmar_selecao(descricao: str) -> bool:
    print()
    resposta = input(f"Confirma a sua seleção? ({descricao}) [s/N]: ").strip().lower()

    return resposta in ["s", "sim", "y", "yes"]


def simular_limpeza(pasta: Path) -> None:
    itens = listar_itens(pasta)

    if not itens:
        return

    print("\nSimulação concluída. Nada foi apagado.")


def limpar_para_lixeira(pasta: Path) -> None:
    itens = listar_itens(pasta)

    if not itens:
        return

    for item in itens:
        mover_para_lixeira(item)

    print("\nLimpeza concluída. Os arquivos foram movidos para a lixeira.")


def limpar_permanente(pasta: Path) -> None:
    itens = listar_itens(pasta)

    if not itens:
        return

    for item in itens:
        apagar_permanente(item)

    print("\nLimpeza concluída. Os arquivos foram apagados permanentemente.")


def escolher_pasta_manual() -> Path | None:
    caminho = input("\nDigite o caminho da pasta de screenshots: ").strip()

    if not caminho:
        print("\nNenhum caminho informado.")
        return None

    pasta = Path(caminho).expanduser()

    if not pasta.exists() or not pasta.is_dir():
        print(f"\nO caminho informado não existe ou não é uma pasta: {pasta}")
        return None

    return pasta


def exibir_menu() -> str:
    print("\n========== Limpador de Screenshots ==========")
    print("1 - Simular limpeza")
    print("2 - Limpar screenshots movendo para a lixeira")
    print("3 - Apagar screenshots permanentemente")
    print("4 - Escolher outra pasta manualmente")
    print("0 - Sair")
    print("============================================")

    return input("Escolha uma opção: ").strip()


def main() -> None:
    pasta = encontrar_pasta_screenshots()

    if pasta is None:
        print("\nNão encontrei a pasta de screenshots automaticamente.")
        print("Use a opção 4 para informar o caminho manualmente.")

    while True:
        opcao = exibir_menu()

        if opcao == "0":
            print("\nSaindo...")
            sys.exit(0)

        if opcao == "4":
            nova_pasta = escolher_pasta_manual()

            if nova_pasta is not None:
                pasta = nova_pasta
                print(f"\nPasta selecionada: {pasta}")

            continue

        if pasta is None:
            print("\nNenhuma pasta de screenshots selecionada.")
            print("Escolha a opção 4 para informar uma pasta manualmente.")
            continue

        if opcao == "1":
            descricao = f"Simular limpeza da pasta: {pasta}"

            if confirmar_selecao(descricao):
                simular_limpeza(pasta)
            else:
                print("\nOperação cancelada.")

        elif opcao == "2":
            descricao = f"Mover todos os itens da pasta para a lixeira: {pasta}"

            if confirmar_selecao(descricao):
                limpar_para_lixeira(pasta)
            else:
                print("\nOperação cancelada.")

        elif opcao == "3":
            descricao = f"Apagar permanentemente todos os itens da pasta: {pasta}"

            if confirmar_selecao(descricao):
                limpar_permanente(pasta)
            else:
                print("\nOperação cancelada.")

        else:
            print("\nOpção inválida. Tente novamente.")


if __name__ == "__main__":
    main()