# -*- coding: utf-8 -*-
"""Fase 222 — Cidade 05 | Conceito: testar divisibilidade exata (% == 0) dentro de if."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if_mod = any(
        isinstance(no, ast.If)
        and any(isinstance(m, ast.BinOp) and isinstance(m.op, ast.Mod) for m in ast.walk(no.test))
        for no in ast.walk(arvore)
    )
    ok = env.get("divisivel_setor5")
    if tem_if_mod and isinstance(ok, bool) and ok is True:
        return None
    if not tem_if_mod:
        return "Use % na condição de um if para testar divisibilidade exata."
    return "A variável divisivel_setor5 deve ser True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 222,
    "titulo": "Divisibilidade Exata no if",
    "conceito_logica": "Teste de resto zero (% == 0) na condição de um if",
    "boas_vindas_aria": "Na Fase 222 você usa % dentro de um if para confirmar divisibilidade exata na Cidade 05.",
    "missoes": [
        {
            "titulo": "Confirmar divisivel_setor5 = True com % no if",
            "objetivo": "Use % na condição do if e deixe divisivel_setor5 = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: % na condição do if",
                    "paragrafos": [
                        "Colocar % direto no teste de um if permite saber na hora se um número divide outro sem sobra.",
                        "Quando o resto é 0, a divisão é exata.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma variável numérica, use % na condição do if e defina divisivel_setor5 = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Condição", "if deve usar %."],
                ["Resultado", "divisivel_setor5 deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Divisibilidade exata confirmada! Energia atual: {energia}.",
            "dicas": [
                "Crie ciclo = 15.",
                "Use if ciclo % 5 == 0: divisivel_setor5 = True.",
                "15 dividido por 5 deixa resto 0.",
            ],
        }
    ],
}