# -*- coding: utf-8 -*-
"""Fase 181 — Cidade 04 | Conceito: somar sequência em saltos de 2 com range()."""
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
    soma = env.get("soma_salto6")
    if tem_for and tem_range_3 and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 9:
        return None
    if not (tem_for and tem_range_3):
        return "Use for com range(inicio, fim, passo) de 3 argumentos para calcular soma_salto6."
    return "Faça soma_salto6 chegar a pelo menos 9."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 181,
    "titulo": "Sequência em Saltos de 2",
    "conceito_logica": "Acumulação sobre range(inicio, fim, 2) em laço for",
    "boas_vindas_aria": "Na Fase 181 você percorre uma sequência com salto de 2 usando range() e acumula em soma_salto6.",
    "missoes": [
        {
            "titulo": "Acumular soma_salto6 >= 9 com range() de 3 argumentos",
            "objetivo": "Use for com range() de 3 argumentos e deixe soma_salto6 >= 9.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Saltos em sequência",
                    "paragrafos": [
                        "Usar passo 2 em range(1, 8, 2) gera 1, 3, 5, 7 sem precisar testar paridade manualmente.",
                        "É uma forma direta de percorrer elementos alternados.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_salto6 = 0, use for com range() de 3 argumentos e acumule >= 9.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Use for com range() de 3 argumentos."],
                ["Meta", "soma_salto6 >= 9."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Sequência em saltos concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_salto6 = 0.",
                "Use for k in range(1, 8, 2): e dentro faça soma_salto6 += k.",
                "1 + 3 + 5 + 7 resulta em 16 (>= 9).",
            ],
        }
    ],
}