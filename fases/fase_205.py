# -*- coding: utf-8 -*-
"""Fase 205 — Cidade 05 | Conceito: sequência decrescente com passo negativo em range()."""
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
    soma = env.get("soma_regressiva7")
    if tem_for and tem_range_3 and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 12:
        return None
    if not (tem_for and tem_range_3):
        return "Use for com range(inicio, fim, passo) de 3 argumentos para calcular soma_regressiva7."
    return "Faça soma_regressiva7 chegar a pelo menos 12."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 205,
    "titulo": "Sequência Decrescente em range()",
    "conceito_logica": "Contagem regressiva com passo negativo em for e range()",
    "boas_vindas_aria": "Na Fase 205 você percorre uma sequência decrescente com range() de 3 argumentos e soma em soma_regressiva7.",
    "missoes": [
        {
            "titulo": "Acumular soma_regressiva7 >= 12 em ordem decrescente",
            "objetivo": "Use for com range() de 3 argumentos e deixe soma_regressiva7 >= 12.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Passo negativo em range()",
                    "paragrafos": [
                        "Quando o terceiro argumento de range() é negativo (como -1), a contagem caminha de um número maior para um menor.",
                        "Lembre-se de que o limite final não é incluído na sequência.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_regressiva7 = 0, use for com range() decrescente de 3 argumentos e acumule >= 12.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Use for com range() de 3 argumentos."],
                ["Meta", "soma_regressiva7 >= 12."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Sequência decrescente concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_regressiva7 = 0.",
                "Use for n in range(6, 1, -1): e dentro faça soma_regressiva7 += n.",
                "6 + 5 + 4 + 3 + 2 resulta em 20 (>= 12).",
            ],
        }
    ],
}