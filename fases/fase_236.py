# -*- coding: utf-8 -*-
"""Fase 236 — Cidade 05 | Conceito: inverter booleano com not."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_not = any(isinstance(no, ast.UnaryOp) and isinstance(no.op, ast.Not) for no in ast.walk(arvore))
    ok = env.get("liberado_setor5")
    if tem_not and isinstance(ok, bool) and ok is True:
        return None
    if not tem_not:
        return "Use o operador not para definir liberado_setor5."
    return "A variável liberado_setor5 deve terminar com True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 236,
    "titulo": "Inversão Booleana com not",
    "conceito_logica": "Negação lógica (not) sobre variável booleana na Cidade 05",
    "boas_vindas_aria": "Na Fase 236 você usa not sobre uma variável booleana para confirmar liberado_setor5.",
    "missoes": [
        {
            "titulo": "Definir liberado_setor5 = True usando not",
            "objetivo": "Use not no código e deixe liberado_setor5 = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Negar estado booleano",
                    "paragrafos": [
                        "O operador not inverte o valor lógico: not False vira True e not True vira False.",
                        "É útil quando uma variável indica bloqueio ou pendente.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina bloqueio = False e use not para deixar liberado_setor5 = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operador", "Use not."],
                ["Resultado", "liberado_setor5 deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Estado liberado com not! Energia atual: {energia}.",
            "dicas": [
                "Comece com bloqueio = False.",
                "Escreva liberado_setor5 = not bloqueio.",
                "not False resulta em True.",
            ],
        }
    ],
}