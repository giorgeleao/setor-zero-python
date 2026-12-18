# -*- coding: utf-8 -*-
"""Fase 274 — Cidade 06 | Conceito: escolha com if not / else para estado booleano."""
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
    ok = env.get("acesso_liberado6")
    if tem_if_else_not and isinstance(ok, bool) and ok is True:
        return None
    if not tem_if_else_not:
        return "Use if not ...: com else: para definir acesso_liberado6."
    return "A variável acesso_liberado6 deve ser True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 274,
    "titulo": "Acesso com if not / else no Setor 6",
    "conceito_logica": "Ramificação if not / else definindo estado booleano",
    "boas_vindas_aria": "Na Fase 274 você usa if not com else para confirmar acesso_liberado6 na Cidade 06.",
    "missoes": [
        {
            "titulo": "Confirmar acesso_liberado6 = True com if not / else",
            "objetivo": "Use if not ...: e else: para deixar acesso_liberado6 = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: if not / else em estados",
                    "paragrafos": [
                        "Quando uma variável indica bloqueio, testar if not bloqueio: deixa explícito que o caminho está livre.",
                        "O else define o caso em que há bloqueio.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina bloqueio = False, use if not bloqueio: com else: e deixe acesso_liberado6 = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if not com else."],
                ["Resultado", "acesso_liberado6 deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Acesso liberado com if not / else! Energia atual: {energia}.",
            "dicas": [
                "Comece com bloqueio = False.",
                "Use if not bloqueio: acesso_liberado6 = True else: acesso_liberado6 = False.",
                "Como bloqueio é False, acesso_liberado6 fica True.",
            ],
        }
    ],
}