# -*- coding: utf-8 -*-
"""Fase 134 — Cidade 03 | Conceito: not aplicado a comparação entre parênteses."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_not_comp = any(
        isinstance(no, ast.UnaryOp) and isinstance(no.op, ast.Not) and isinstance(no.operand, ast.Compare)
        for no in ast.walk(arvore)
    )
    ok = env.get("fora_de_alerta")
    if tem_not_comp and isinstance(ok, bool) and ok is True:
        return None
    if not tem_not_comp:
        return "Use not sobre uma comparação entre parênteses, ex.: not (falha > 0)."
    return "A variável fora_de_alerta deve terminar com True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 134,
    "titulo": "Negação de Comparação com not",
    "conceito_logica": "Inversão de expressão comparativa usando not (...)",
    "boas_vindas_aria": "Na Fase 134 você aplica not diretamente sobre uma comparação entre parênteses.",
    "missoes": [
        {
            "titulo": "Definir fora_de_alerta = True com not (...)",
            "objetivo": "Use not (...) sobre uma comparação e deixe fora_de_alerta = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Negar uma comparação",
                    "paragrafos": [
                        "Colocar uma comparação entre parênteses e usar not na frente inverte o resultado booleano.",
                        "Se a comparação dentro dos parênteses for False, not (...) vira True.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma variável, use not (...) em uma comparação falsa e defina fora_de_alerta = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operador", "Use not sobre uma comparação."],
                ["Resultado", "fora_de_alerta deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Negação de comparação validada! Energia atual: {energia}.",
            "dicas": [
                "Defina falha = 0.",
                "Escreva fora_de_alerta = not (falha > 0).",
                "Como falha > 0 é False, not (False) vira True.",
            ],
        }
    ],
}