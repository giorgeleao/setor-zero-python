# -*- coding: utf-8 -*-
"""Fase 85 — Cidade 02: Malha Conectada | Conceito: combinar and e or com clareza."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_and = any(isinstance(no, ast.BoolOp) and isinstance(no.op, ast.And) for no in ast.walk(arvore))
    tem_or = any(isinstance(no, ast.BoolOp) and isinstance(no.op, ast.Or) for no in ast.walk(arvore))
    autorizado = env.get("autorizado")
    if tem_and and tem_or and isinstance(autorizado, bool) and autorizado is True:
        return None
    if not (tem_and and tem_or):
        return "Combine and e or na mesma expressão lógica para testar regras compostas."
    return "A variável autorizado deve terminar com True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 85,
    "titulo": "Regra Composta com and e or",
    "conceito_logica": "Combinação de operadores lógicos and e or",
    "boas_vindas_aria": "Na Fase 85 você combina and e or para expressar regras mais ricas na malha.",
    "missoes": [
        {
            "titulo": "Avaliar regra composta com and e or",
            "objetivo": "Use and e or no código e defina autorizado = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Combinando and e or",
                    "paragrafos": [
                        "Regras reais costumam juntar condições obrigatórias (and) com alternativas (or).",
                        "Usar parênteses deixa claro qual parte é avaliada primeiro.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Escreva uma expressão com and e or que resulte em autorizado = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operadores", "Use tanto and quanto or."],
                ["Resultado", "autorizado deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Regra lógica composta validada! Energia atual: {energia}.",
            "dicas": [
                "Defina variáveis como ativo = 1, plano_a = 1 e plano_b = 0.",
                "Use autorizado = (ativo == 1) and ((plano_a == 1) or (plano_b == 1)).",
                "Verifique se o resultado final é True.",
            ],
        }
    ],
}