# -*- coding: utf-8 -*-
"""Fase 166 — Cidade 04 | Conceito: combinar or e not em expressão lógica."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_or = any(isinstance(no, ast.BoolOp) and isinstance(no.op, ast.Or) for no in ast.walk(arvore))
    tem_not = any(isinstance(no, ast.UnaryOp) and isinstance(no.op, ast.Not) for no in ast.walk(arvore))
    ok = env.get("acesso_alternativo")
    if tem_or and tem_not and isinstance(ok, bool) and ok is True:
        return None
    if not (tem_or and tem_not):
        return "Use or e not juntos na mesma expressão para definir acesso_alternativo."
    return "A variável acesso_alternativo deve terminar com True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 166,
    "titulo": "Combinação de or e not",
    "conceito_logica": "Expressão lógica combinando disjunção (or) e negação (not)",
    "boas_vindas_aria": "Na Fase 166 você combina or e not para validar acesso_alternativo.",
    "missoes": [
        {
            "titulo": "Validar acesso_alternativo = True com or e not",
            "objetivo": "Use or e not no código e deixe acesso_alternativo = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: or + not",
                    "paragrafos": [
                        "Combinar or com not permite aceitar uma rota alternativa ou a ausência de bloqueio.",
                        "Use parênteses para deixar clara a relação entre as partes.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use or e not para obter acesso_alternativo = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operadores", "Use or e not."],
                ["Resultado", "acesso_alternativo deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Acesso alternativo validado com or e not! Energia atual: {energia}.",
            "dicas": [
                "Crie chave_reserva = True e bloqueio = True.",
                "Escreva acesso_alternativo = chave_reserva or (not bloqueio).",
                "Como chave_reserva é True, o resultado final é True.",
            ],
        }
    ],
}