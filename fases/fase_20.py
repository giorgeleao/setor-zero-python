# -*- coding: utf-8 -*-
"""Fase 20: Ronda dos Drones — Repetição com for e range() no Setor Zero."""
import ast


def _tem_for_range(arvore):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_range = any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id == "range"
        for no in ast.walk(arvore)
    )
    return tem_for and tem_range


def _tem_print(arvore):
    return any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id == "print"
        for no in ast.walk(arvore)
    )


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_for_range(arvore):
        return "Use um laço for com range(...) para repetir os passos da ronda."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not linhas:
        return "Exiba mensagens na tela durante a ronda usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_for_range(arvore):
        return "Mantenha o laço for com range(...) na sua solução."
    passos = env.get("passos_ronda")
    if not isinstance(passos, int) or isinstance(passos, bool) or passos < 3:
        return "Conte os passos na variável passos_ronda até chegar a pelo menos 3."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not _tem_print(arvore) or not linhas:
        return "Use print(passos_ronda) para mostrar o total de passos na tela."
    return None


FASE = {
    "numero": 20,
    "titulo": "Ronda dos Drones",
    "boas_vindas_aria": (
        "Capítulo 2 — Primeiros Passos: A iluminação noturna está pronta. Agora os "
        "drones precisam repetir a ronda pelos pontos de vigilância usando for e range()."
    ),
    "regras_ast": [
        ["for ... in range(...):", "Repete o bloco indentado uma quantidade definida de vezes."],
        ["print(...)", "Exibe o andamento ou o resultado da ronda no console."],
        ["Sem exec/eval", "Validação segura pela árvore sintática (AST)."],
    ],
    "missoes": [
        {
            "titulo": "Executar Passos da Ronda",
            "objetivo": "Use for com range(...) e exiba mensagens da ronda usando print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 15,
            "sucesso": (
                "Os drones completaram a primeira varredura e acenderam as "
                "torres de vigilância do perímetro! Energia atual: {energia}."
            ),
            "dicas": [
                "Escreva for passo in range(3): com a linha indentada logo abaixo.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Patrulha do Perímetro",
                    "paragrafos": [
                        "Para manter o Setor Zero seguro durante a noite, os drones precisam inspecionar vários pontos em sequência.",
                        "ARIA explica: 'Com for e range(), o Python repete o bloco indentado sem você precisar copiar a mesma linha várias vezes.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Crie um laço for com range(...) e chame print(...) dentro dele para registrar cada volta.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'for volta in range(2):\n    print("Checando posto")',
                },
            ],
        },
        {
            "titulo": "Contabilizar Passos da Ronda",
            "objetivo": "Conte os passos em passos_ronda (>= 3) dentro do for e exiba com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 25,
            "sucesso": (
                "A ronda de 3+ passos foi concluída e consolidou o avanço "
                "do Capítulo 2 no Setor Zero! Energia atual: {energia}."
            ),
            "dicas": [
                "Comece com passos_ronda = 0 antes do for e some += 1 (ou passos_ronda + 1) dentro do bloco.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Relatório do Perímetro",
                    "paragrafos": [
                        "Ao fim da patrulha, o sistema precisa somar quantos passos foram executados e mostrar o total no console.",
                        "ARIA diz: 'Guarde em passos_ronda e chame print(passos_ronda) para fechar o ciclo.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Use for com range(...) para contar pelo menos 3 passos em passos_ronda e imprima com print(passos_ronda).",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "contador = 0\nfor item in range(3):\n    contador += 1\nprint(contador)",
                },
            ],
        },
    ],
}