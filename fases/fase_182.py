# -*- coding: utf-8 -*-
"""Fase 182 — Cidade 06 | Conceito: igualdade (==) em if/else definindo valor numérico."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if_else_eq = any(
        isinstance(no, ast.If)
        and len(no.orelse) > 0
        and isinstance(no.test, ast.Compare)
        and any(isinstance(op, ast.Eq) for op in no.test.ops)
        for no in ast.walk(arvore)
    )
    bonus = env.get("bonus_sinc")
    if tem_if_else_eq and isinstance(bonus, (int, float)) and not isinstance(bonus, bool) and bonus >= 10:
        return None
    if not tem_if_else_eq:
        return "Use if e else testando == para definir bonus_sinc."
    return "A variável bonus_sinc deve ser >= 10."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 182,
    "titulo": "Bônus por Igualdade (==)",
    "conceito_logica": "Decisão if / else com == atribuindo valor numérico",
    "boas_vindas_aria": "Na Fase 182 você testa == dentro de if e else para definir bonus_sinc.",
    "missoes": [
        {
            "titulo": "Definir bonus_sinc >= 10 com if ... == ... e else",
            "objetivo": "Use if e else com == para deixar bonus_sinc >= 10.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Igualdade em if / else",
                    "paragrafos": [
                        "Quando dois valores coincidem (==), você pode liberar um bônus específico no ramo do if.",
                        "Caso contrário, o else define um valor alternativo.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina dois valores iguais, use if ... == ... e else e deixe bonus_sinc >= 10.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if e else com ==."],
                ["Resultado", "bonus_sinc >= 10."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Bônus por igualdade aplicado! Energia atual: {energia}.",
            "dicas": [
                "Crie codigo_atual = 7 e codigo_alvo = 7.",
                "Use if codigo_atual == codigo_alvo: bonus_sinc = 15 else: bonus_sinc = 0.",
                "Como são iguais, bonus_sinc fica 15.",
            ],
        }
    ],
}