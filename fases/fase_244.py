# -*- coding: utf-8 -*-
"""Fase 244 — Cidade 05 | Conceito: combinar and e not em expressão booleana."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_and = any(isinstance(no, ast.BoolOp) and isinstance(no.op, ast.And) for no in ast.walk(arvore))
    tem_not = any(isinstance(no, ast.UnaryOp) and isinstance(no.op, ast.Not) for no in ast.walk(arvore))
    ok = env.get("liberado_and_not5")
    if tem_and and tem_not and isinstance(ok, bool) and ok is True:
        return None
    if not (tem_and and tem_not):
        return "Use and e not juntos na mesma expressão para definir liberado_and_not5."
    return "A variável liberado_and_not5 deve terminar com True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 244,
    "titulo": "Combinação de and e not",
    "conceito_logica": "Expressão lógica combinando conjunção (and) e negação (not) na Cidade 05",
    "boas_vindas_aria": "Na Fase 244 você combina and e not para validar liberado_and_not5.",
    "missoes": [
        {
            "titulo": "Validar liberado_and_not5 = True com and e not",
            "objetivo": "Use and e not no código e deixe liberado_and_not5 = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: and + not na Cidade 05",
                    "paragrafos": [
                        "Combinar and com not permite exigir um sinal ativo E a ausência de falha ao mesmo tempo.",
                        "Use parênteses para deixar a leitura bem clara.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use and e not para obter liberado_and_not5 = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operadores", "Use and e not."],
                ["Resultado", "liberado_and_not5 deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Combinação and e not validada! Energia atual: {energia}.",
            "dicas": [
                "Defina ativo = True e falha = False.",
                "Escreva liberado_and_not5 = ativo and (not falha).",
                "True and (not False) resulta em True.",
            ],
        }
    ],
}