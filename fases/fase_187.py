# -*- coding: utf-8 -*-
"""Fase 187 — Cidade 06 | Conceito: usar not em if/else para escolher caminho."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if_else_not = any(
        isinstance(no, ast.If)
        and len(no.orelse) > 0
        and isinstance(no.test, ast.UnaryOp)
        and isinstance(no.test.op, ast.Not)
        for no in ast.walk(arvore)
    )
    ok = env.get("modo_livre")
    if tem_if_else_not and isinstance(ok, bool) and ok is True:
        return None
    if not tem_if_else_not:
        return "Use if not ...: com else: para definir modo_livre."
    return "A variável modo_livre deve ser True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 187,
    "titulo": "Escolha com if not / else",
    "conceito_logica": "Ramificação if not / else baseada em negação booleana",
    "boas_vindas_aria": "Na Fase 187 você usa if not com else para ativar modo_livre quando não há travamento.",
    "missoes": [
        {
            "titulo": "Ativar modo_livre = True com if not / else",
            "objetivo": "Use if not ...: e else: para deixar modo_livre = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: if not com else",
                    "paragrafos": [
                        "Quando testamos if not travado:, o bloco principal roda se travado for False.",
                        "O else cobre o caso em que travado é True.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina travado = False, use if not travado: com else: e deixe modo_livre = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if not com else."],
                ["Resultado", "modo_livre deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Modo livre ativado com if not / else! Energia atual: {energia}.",
            "dicas": [
                "Comece com travado = False.",
                "Use if not travado: modo_livre = True else: modo_livre = False.",
                "Como travado é False, modo_livre fica True.",
            ],
        }
    ],
}