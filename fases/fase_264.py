# -*- coding: utf-8 -*-
"""Fase 264 — Cidade 06 | Conceito: combinar not e and na Cidade 06."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_and = any(isinstance(no, ast.BoolOp) and isinstance(no.op, ast.And) for no in ast.walk(arvore))
    tem_not = any(isinstance(no, ast.UnaryOp) and isinstance(no.op, ast.Not) for no in ast.walk(arvore))
    ok = env.get("checado_not_and6")
    if tem_and and tem_not and isinstance(ok, bool) and ok is True:
        return None
    if not (tem_and and tem_not):
        return "Use and e not juntos na mesma expressão para definir checado_not_and6."
    return "A variável checado_not_and6 deve terminar com True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 264,
    "titulo": "Combinação de not e and na Cidade 06",
    "conceito_logica": "Expressão lógica combinando negação (not) e conjunção (and)",
    "boas_vindas_aria": "Na Fase 264 você combina not e and para validar checado_not_and6 na Cidade 06.",
    "missoes": [
        {
            "titulo": "Validar checado_not_and6 = True com not e and",
            "objetivo": "Use not e and no código e deixe checado_not_and6 = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: not + and no Setor 6",
                    "paragrafos": [
                        "Combinar not com and permite exigir que um sinal esteja ativo e que não haja bloqueio.",
                        "Use parênteses para deixar a leitura bem clara.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use not e and para obter checado_not_and6 = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operadores", "Use not e and."],
                ["Resultado", "checado_not_and6 deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Combinação not e and validada! Energia atual: {energia}.",
            "dicas": [
                "Defina sinal_ok = True e bloqueio = False.",
                "Escreva checado_not_and6 = sinal_ok and (not bloqueio).",
                "True and (not False) resulta em True.",
            ],
        }
    ],
}