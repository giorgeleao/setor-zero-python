# -*- coding: utf-8 -*-
"""Fase 3: Carga das Células — Soma de inteiros (+) no Setor Zero."""
import ast


def _tem_soma(arvore):
    return any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Add) for no in ast.walk(arvore))


def _tem_print(arvore):
    return any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id == "print"
        for no in ast.walk(arvore)
    )


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_soma(arvore):
        return "Use o sinal de mais (+) para somar os valores de energia das células."
    total = env.get("carga_total")
    if not isinstance(total, int) or isinstance(total, bool) or total <= 0:
        return "Guarde a soma em uma variável chamada carga_total com um número inteiro maior que zero."
    return None


def _verificar_m2(arvore, saida, env, ini):
    total = env.get("carga_total")
    if not isinstance(total, int) or isinstance(total, bool) or total <= 0:
        return "Calcule carga_total somando dois números inteiros antes de exibir."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not _tem_print(arvore) or not linhas:
        return "Use print(carga_total) para mostrar a soma no console."
    return None


FASE = {
    "numero": 3,
    "titulo": "Carga das Células",
    "boas_vindas_aria": (
        "Capítulo 1 — O Blecaute: A praça já tem identidade e luz básica. Agora duas "
        "células solares no telhado começaram a acumular carga e precisam ser somadas."
    ),
    "regras_ast": [
        ["Soma (+)", "Some números inteiros (sem aspas) para calcular carga_total."],
        ["print(...)", "Mostre o resultado calculado na tela."],
        ["Sem exec/eval", "Validação segura pela árvore sintática (AST)."],
    ],
    "missoes": [
        {
            "titulo": "Somar Duas Células",
            "objetivo": "Some dois números inteiros com + e guarde o resultado em carga_total.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 15,
            "sucesso": (
                "A soma das células alimentou o barramento principal e acendeu os "
                "holofotes da torre! Energia atual: {energia}."
            ),
            "dicas": [
                "Escreva números sem aspas para que o Python faça conta matemática e não junte texto.",
                "Guarde o resultado em carga_total = ...",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: O Telhado da Subestação",
                    "paragrafos": [
                        "Duas baterias solares do telhado acabaram de sair do modo de espera e marcam leituras separadas.",
                        "ARIA observa o gráfico: 'Para saber quanta energia temos de verdade, precisamos somar os dois números com +.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Crie carga_total somando dois números inteiros com o operador +.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "caixas_reservadas = 12 + 8\nprint(caixas_reservadas)",
                },
            ],
        },
        {
            "titulo": "Mostrar Carga no Painel",
            "objetivo": "Exiba carga_total no console usando print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 20,
            "sucesso": (
                "O painel exibiu a carga somada e liberou energia para o quarteirão "
                "da estação! Energia atual: {energia}."
            ),
            "dicas": [
                "Use print(carga_total) após calcular a variável.",
                "Confira se carga_total foi criada antes da linha do print().",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Luz na Estação",
                    "paragrafos": [
                        "Os cabos do quarteirão aguardam o valor total para distribuir a energia com segurança.",
                        "ARIA diz: 'Mostre carga_total na tela para que o sistema confirme o nível disponível.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Mantenha carga_total calculada e chame print(carga_total) para exibir o valor.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "total_pecas = 5 + 15\nprint(total_pecas)",
                },
            ],
        },
    ],
}