# -*- coding: utf-8 -*-
"""Fase 54 — Cidade 02: Malha Conectada | Conceito: subtração e controle de saldo."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    usou_sub = any(
        (isinstance(no, ast.BinOp) and isinstance(no.op, ast.Sub))
        or (isinstance(no, ast.AugAssign) and isinstance(no.op, ast.Sub))
        for no in ast.walk(arvore)
    )
    restante = env.get("restante")
    if usou_sub and isinstance(restante, (int, float)) and not isinstance(restante, bool) and restante > 0:
        return None
    if not usou_sub:
        return "Use subtração (- ou -=) para calcular o valor restante."
    return "A variável restante precisa ser maior que zero após a subtração."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 54,
    "titulo": "Desconto de Perda na Linha",
    "conceito_logica": "Subtração e preservação de saldo positivo",
    "boas_vindas_aria": "Na Fase 54 você usa subtração para descontar perdas da linha e manter restante positivo.",
    "missoes": [
        {
            "titulo": "Calcular restante positivo",
            "objetivo": "Use subtração para definir restante com valor maior que 0.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Subtração em lógica",
                    "paragrafos": [
                        "Subtrações ajudam a descontar custos, perdas ou consumos de um total.",
                        "Para o sistema seguir estável, o valor final em restante deve ficar acima de 0.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Calcule restante usando subtração e garanta que restante > 0.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Subtração", "Utilize - ou -= no código."],
                ["Resultado", "restante deve existir e ser > 0."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Saldo da linha verificado! Energia atual: {energia}.",
            "dicas": [
                "Comece com um valor total maior do que o valor descontado.",
                "Guarde o resultado final na variável restante.",
                "Exemplo de estrutura: restante = 50 - 15",
            ],
        }
    ],
}