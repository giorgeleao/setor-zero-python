# -*- coding: utf-8 -*-
"""Fase 87 — Cidade 02: Malha Conectada | Conceito: acumulador multiplicativo em laço."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_loop = any(isinstance(no, (ast.For, ast.While)) for no in ast.walk(arvore))
    tem_mult = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mult) for no in ast.walk(arvore))
    fator = env.get("fator_amplificado")
    if tem_loop and tem_mult and isinstance(fator, (int, float)) and not isinstance(fator, bool) and fator >= 16:
        return None
    if not (tem_loop and tem_mult):
        return "Combine um laço (for ou while) com multiplicação (*) para ampliar fator_amplificado."
    return "Faça fator_amplificado chegar a pelo menos 16."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 87,
    "titulo": "Amplificação em Cadeia (*)",
    "conceito_logica": "Crescimento por multiplicação dentro de repetição",
    "boas_vindas_aria": "Na Fase 87 você usa multiplicação dentro de um laço para ampliar um sinal em etapas.",
    "missoes": [
        {
            "titulo": "Ampliar fator_amplificado no laço",
            "objetivo": "Use laço e * para fazer fator_amplificado atingir >= 16.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Escalonamento multiplicativo",
                    "paragrafos": [
                        "Quando um valor cresce multiplicando por um fator a cada etapa, o avanço é proporcional.",
                        "Comece com um valor inicial diferente de zero para não zerar a multiplicação.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie fator_amplificado (ex.: 2), multiplique em um laço e termine com valor >= 16.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use um laço e multiplicação (*)."],
                ["Resultado", "fator_amplificado deve ser >= 16."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Sinal amplificado com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Comece com fator_amplificado = 2.",
                "Use for i in range(3): e dentro faça fator_amplificado = fator_amplificado * 2.",
                "2 -> 4 -> 8 -> 16.",
            ],
        }
    ],
}