# -*- coding: utf-8 -*-
"""Fase 146 — Cidade 04 | Conceito: combinar not e and em expressão lógica."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_not = any(isinstance(no, ast.UnaryOp) and isinstance(no.op, ast.Not) for no in ast.walk(arvore))
    tem_and = any(isinstance(no, ast.BoolOp) and isinstance(no.op, ast.And) for no in ast.walk(arvore))
    ok = env.get("rota_segura")
    if tem_not and tem_and and isinstance(ok, bool) and ok is True:
        return None
    if not (tem_not and tem_and):
        return "Use not e and juntos na mesma expressão para definir rota_segura."
    return "A variável rota_segura deve terminar com True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 146,
    "titulo": "Combinação de not e and",
    "conceito_logica": "Expressão lógica combinando negação (not) e conjunção (and)",
    "boas_vindas_aria": "Na Fase 146 você combina not e and para validar rota_segura.",
    "missoes": [
        {
            "titulo": "Validar rota_segura = True com not e and",
            "objetivo": "Use not e and no código e deixe rota_segura = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: not + and",
                    "paragrafos": [
                        "Combinar not com and permite exigir que uma condição não ocorra E outra ocorra.",
                        "Use parênteses quando quiser deixar a leitura bem clara.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use not e and para obter rota_segura = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operadores", "Use not e and."],
                ["Resultado", "rota_segura deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Rota segura validada com not e and! Energia atual: {energia}.",
            "dicas": [
                "Defina falha = False e energia_ok = True.",
                "Escreva rota_segura = (not falha) and energia_ok.",
                "not False é True e True and True resulta em True.",
            ],
        }
    ],
}