# -*- coding: utf-8 -*-
"""Fase 228 — Cidade 05 | Conceito: combinar and e or em expressão booleana."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    ops = {type(no.op) for no in ast.walk(arvore) if isinstance(no, ast.BoolOp)}
    tem_and_or = (ast.And in ops) and (ast.Or in ops)
    ok = env.get("regra_composta5")
    if tem_and_or and isinstance(ok, bool) and ok is True:
        return None
    if not tem_and_or:
        return "Combine and e or na mesma expressão para definir regra_composta5."
    return "A variável regra_composta5 deve terminar com True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 228,
    "titulo": "Expressão com and e or",
    "conceito_logica": "Combinação de conjunção (and) e disjunção (or) em expressão lógica",
    "boas_vindas_aria": "Na Fase 228 você combina and e or para validar regra_composta5.",
    "missoes": [
        {
            "titulo": "Validar regra_composta5 = True com and e or",
            "objetivo": "Use and e or no código e deixe regra_composta5 = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: and + or combinados",
                    "paragrafos": [
                        "Ao combinar and e or, usar parênteses deixa claro quais condições precisam ocorrer juntas e quais servem como alternativa.",
                        "Confira se o resultado final avalia como True.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use and e or para obter regra_composta5 = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operadores", "Use and e or."],
                ["Resultado", "regra_composta5 deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Regra composta validada! Energia atual: {energia}.",
            "dicas": [
                "Crie a = True, b = True e c = False.",
                "Escreva regra_composta5 = (a and b) or c.",
                "(True and True) or False resulta em True.",
            ],
        }
    ],
}