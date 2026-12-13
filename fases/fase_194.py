# -*- coding: utf-8 -*-
"""Fase 194 — Cidade 06 | Conceito: duas comparações combinadas com or."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_or = any(isinstance(no, ast.BoolOp) and isinstance(no.op, ast.Or) for no in ast.walk(arvore))
    ok = env.get("alerta_ou_pico")
    if tem_or and isinstance(ok, bool) and ok is True:
        return None
    if not tem_or:
        return "Use o operador or para combinar duas comparações e definir alerta_ou_pico."
    return "A variável alerta_ou_pico deve ser True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 194,
    "titulo": "Duas Comparações com or",
    "conceito_logica": "Combinação de expressões comparativas usando operador or",
    "boas_vindas_aria": "Na Fase 194 você junta duas comparações com or para definir alerta_ou_pico.",
    "missoes": [
        {
            "titulo": "Definir alerta_ou_pico = True com or",
            "objetivo": "Combine duas comparações com or e deixe alerta_ou_pico = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Comparações ligadas por or",
                    "paragrafos": [
                        "Você pode ligar duas comparações com or quando qualquer uma delas já indica a situação desejada.",
                        "Se ao menos uma comparação for verdadeira, o or retorna True.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie variáveis, ligue duas comparações com or e deixe alerta_ou_pico = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operador", "Use or."],
                ["Resultado", "alerta_ou_pico deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Comparações com or validadas! Energia atual: {energia}.",
            "dicas": [
                "Defina tensao = 95 e temp = 30.",
                "Escreva alerta_ou_pico = (tensao > 80) or (temp > 70).",
                "Como tensao > 80 é True, o resultado é True.",
            ],
        }
    ],
}