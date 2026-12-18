# -*- coding: utf-8 -*-
"""Fase 294 — Cidade 06 | Conceito: combinar and, or e not em expressão booleana."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    ops = {type(no.op) for no in ast.walk(arvore) if isinstance(no, ast.BoolOp)}
    tem_not = any(isinstance(no, ast.UnaryOp) and isinstance(no.op, ast.Not) for no in ast.walk(arvore))
    ok = env.get("validacao_tripla6")
    if (ast.And in ops) and (ast.Or in ops) and tem_not and isinstance(ok, bool) and ok is True:
        return None
    if not ((ast.And in ops) and (ast.Or in ops) and tem_not):
        return "Use and, or e not na mesma expressão para definir validacao_tripla6."
    return "A variável validacao_tripla6 deve terminar com True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 294,
    "titulo": "Combinação Tripla com and, or e not",
    "conceito_logica": "Expressão lógica combinando and, or e not na Cidade 06",
    "boas_vindas_aria": "Na Fase 294 você combina and, or e not para validar validacao_tripla6 na Cidade 06.",
    "missoes": [
        {
            "titulo": "Validar validacao_tripla6 = True com and, or e not",
            "objetivo": "Use and, or e not no código e deixe validacao_tripla6 = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: and + or + not combinados",
                    "paragrafos": [
                        "Reunir and, or e not permite expressar regras compostas com precisão na Cidade 06.",
                        "Use parênteses para deixar a ordem de avaliação bem clara.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use and, or e not para obter validacao_tripla6 = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operadores", "Use and, or e not."],
                ["Resultado", "validacao_tripla6 deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Combinação tripla validada! Energia atual: {energia}.",
            "dicas": [
                "Defina a = True, b = True e erro = False.",
                "Escreva validacao_tripla6 = (a and (not erro)) or b.",
                "(True and True) or True resulta em True.",
            ],
        }
    ],
}