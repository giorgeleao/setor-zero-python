# -*- coding: utf-8 -*-
"""Fase 112 — Cidade 03: Núcleo Violeta | Conceito: contagem regressiva com for e range(..., -1)."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_range_3 = any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id == "range"
        and len(no.args) == 3
        for no in ast.walk(arvore)
    )
    restante = env.get("ciclos_restantes")
    if tem_for and tem_range_3 and isinstance(restante, int) and not isinstance(restante, bool) and restante <= 2:
        return None
    if not (tem_for and tem_range_3):
        return "Use um laço for com range(inicio, fim, -1) para contagem regressiva."
    return "Atualize ciclos_restantes no laço até chegar a 2 ou menos."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 112,
    "titulo": "Regressão com for e Passo -1",
    "conceito_logica": "Contagem regressiva controlada por for e range() com passo -1",
    "boas_vindas_aria": "Na Fase 112 você usa for com passo -1 para percorrer uma contagem de trás para frente.",
    "missoes": [
        {
            "titulo": "Atualizar ciclos_restantes em for decrescente",
            "objetivo": "Use for com range(..., -1) e deixe ciclos_restantes <= 2.",
            "secoes": [
                {
                    "titulo": "Novo conceito: for decrescente",
                    "paragrafos": [
                        "Usar -1 como terceiro argumento de range() faz o índice diminuir de 1 em 1 a cada volta.",
                        "É útil para simular contagens regressivas em ordem decrescente.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie ciclos_restantes = 6, use for c in range(6, 1, -1): e faça ciclos_restantes = c.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Use for com range() de 3 argumentos."],
                ["Resultado", "ciclos_restantes inteiro <= 2."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Contagem regressiva com for concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com ciclos_restantes = 6.",
                "Use for c in range(6, 1, -1): e dentro faça ciclos_restantes = c.",
                "O último valor de c antes de parar em 1 é 2.",
            ],
        }
    ],
}