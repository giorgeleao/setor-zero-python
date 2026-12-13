# -*- coding: utf-8 -*-
"""Fase 81 — Cidade 02: Malha Conectada | Conceito: range(inicio, fim) com início customizado."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_range_2 = any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id == "range"
        and len(no.args) >= 2
        for no in ast.walk(arvore)
    )
    soma = env.get("soma_faixa")
    if tem_for and tem_range_2 and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 15:
        return None
    if not (tem_for and tem_range_2):
        return "Use um laço for com range(inicio, fim) passando dois argumentos."
    return "Acumule em soma_faixa um valor >= 15 durante o laço."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 81,
    "titulo": "Início Definido com range()",
    "conceito_logica": "Uso de range(inicio, fim) para começar de um ponto específico",
    "boas_vindas_aria": "Na Fase 81 você usa range(inicio, fim) para começar a contagem a partir de um número escolhido.",
    "missoes": [
        {
            "titulo": "Somar faixa com range(inicio, fim)",
            "objetivo": "Use for com range(inicio, fim) e deixe soma_faixa >= 15.",
            "secoes": [
                {
                    "titulo": "Novo conceito: range(inicio, fim)",
                    "paragrafos": [
                        "Quando passamos dois números para range(3, 8), a sequência começa em 3 e para antes de 8 (3, 4, 5, 6, 7).",
                        "É útil quando a malha começa a leitura a partir de um nó específico.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina soma_faixa = 0, use for com range(inicio, fim) e some valores até soma_faixa >= 15.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Sintaxe", "Chame range() com pelo menos 2 argumentos dentro de um for."],
                ["Meta", "soma_faixa deve ser >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Faixa com início definido concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_faixa = 0.",
                "Use for n in range(4, 9): e some n em soma_faixa.",
                "4 + 5 + 6 + 7 + 8 resulta em 30.",
            ],
        }
    ],
}