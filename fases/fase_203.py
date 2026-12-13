# -*- coding: utf-8 -*-
"""Fase 203 — Cidade 05 | Conceito: faixa fechada com and dentro de if/else."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if_else_and = any(
        isinstance(no, ast.If)
        and len(no.orelse) > 0
        and isinstance(no.test, ast.BoolOp)
        and isinstance(no.test.op, ast.And)
        for no in ast.walk(arvore)
    )
    ok = env.get("dentro_faixa7")
    if tem_if_else_and and isinstance(ok, bool) and ok is True:
        return None
    if not tem_if_else_and:
        return "Use if e else com uma condição and para testar faixa e definir dentro_faixa7."
    return "A variável dentro_faixa7 deve terminar com True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 203,
    "titulo": "Faixa Fechada com if / else",
    "conceito_logica": "Validação de intervalo numérico com and dentro de if / else",
    "boas_vindas_aria": "Na Fase 203 você testa se um valor está dentro de uma faixa usando and dentro de if / else.",
    "missoes": [
        {
            "titulo": "Confirmar dentro_faixa7 = True com if/else e and",
            "objetivo": "Use if e else com and para deixar dentro_faixa7 = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Intervalo com and",
                    "paragrafos": [
                        "Para checar se um número está entre dois limites, combinamos a comparação inferior e a superior com and.",
                        "O else trata o caso em que o valor fica fora do intervalo.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina um valor dentro da faixa, use if e else com and e deixe dentro_faixa7 = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if e else com and."],
                ["Resultado", "dentro_faixa7 deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Faixa fechada validada! Energia atual: {energia}.",
            "dicas": [
                "Crie sinal = 35.",
                "Use if sinal >= 20 and sinal <= 50: dentro_faixa7 = True else: dentro_faixa7 = False.",
                "35 está entre 20 e 50.",
            ],
        }
    ],
}