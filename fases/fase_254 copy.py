# -*- coding: utf-8 -*-
"""Fase 254 — Cidade 06 | Conceito: expressão lógica com and e or na Cidade 06."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    ops = {type(no.op) for no in ast.walk(arvore) if isinstance(no, ast.BoolOp)}
    tem_and_or = (ast.And in ops) and (ast.Or in ops)
    ok = env.get("via_segura6")
    if tem_and_or and isinstance(ok, bool) and ok is True:
        return None
    if not tem_and_or:
        return "Combine and e or na mesma expressão para definir via_segura6."
    return "A variável via_segura6 deve terminar com True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 254,
    "titulo": "Via Segura com and e or",
    "conceito_logica": "Expressão booleana combinando and e or na Cidade 06",
    "boas_vindas_aria": "Na Fase 254 você combina and e or para validar via_segura6 na Cidade 06.",
    "missoes": [
        {
            "titulo": "Definir via_segura6 = True com and e or",
            "objetivo": "Use and e or no código e deixe via_segura6 = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: and + or no Setor 6",
                    "paragrafos": [
                        "Combinar and e or permite modelar condições conjuntas junto de rotas alternativas.",
                        "Use parênteses para deixar a prioridade clara.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use and e or para obter via_segura6 = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operadores", "Use and e or."],
                ["Resultado", "via_segura6 deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Via segura validada! Energia atual: {energia}.",
            "dicas": [
                "Crie a = True, b = True e c = False.",
                "Escreva via_segura6 = (a and b) or c.",
                "(True and True) or False resulta em True.",
            ],
        }
    ],
}