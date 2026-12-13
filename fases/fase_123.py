# -*- coding: utf-8 -*-
"""Fase 123 — Cidade 03: Núcleo Violeta | Conceito: atualizar número com if/else."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if_else = any(isinstance(no, ast.If) and len(no.orelse) > 0 for no in ast.walk(arvore))
    ajuste = env.get("ajuste_sinal")
    if tem_if_else and isinstance(ajuste, (int, float)) and not isinstance(ajuste, bool) and ajuste >= 10:
        return None
    if not tem_if_else:
        return "Use if e else para calcular ajuste_sinal conforme a condição."
    return "A variável ajuste_sinal deve ser >= 10."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 123,
    "titulo": "Ajuste Numérico com if / else",
    "conceito_logica": "Atribuição numérica condicional com ramificação if e else",
    "boas_vindas_aria": "Na Fase 123 você escolhe qual ajuste numérico aplicar usando if e else.",
    "missoes": [
        {
            "titulo": "Definir ajuste_sinal >= 10 com if/else",
            "objetivo": "Use if e else para definir ajuste_sinal >= 10.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Ajuste por cenário",
                    "paragrafos": [
                        "Um bloco if/else pode definir valores numéricos diferentes para cada cenário.",
                        "Garanta que o ramo executado atribua um número >= 10 a ajuste_sinal.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use if e else e deixe ajuste_sinal >= 10.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if e else."],
                ["Resultado", "ajuste_sinal >= 10."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Ajuste numérico aplicado! Energia atual: {energia}.",
            "dicas": [
                "Crie sinal = 60.",
                "Use if sinal >= 50: ajuste_sinal = 15 else: ajuste_sinal = 5.",
                "Com sinal = 60, ajuste_sinal fica 15.",
            ],
        }
    ],
}