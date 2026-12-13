# -*- coding: utf-8 -*-
"""Fase 102 — Cidade 03: Núcleo Violeta | Conceito: exponenciação com operador **."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_pow = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Pow) for no in ast.walk(arvore))
    pot = env.get("potencia_nucleo")
    if tem_pow and isinstance(pot, (int, float)) and not isinstance(pot, bool) and pot >= 16:
        return None
    if not tem_pow:
        return "Use o operador de potência (**) para calcular potencia_nucleo."
    return "A variável potencia_nucleo deve valer >= 16."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 102,
    "titulo": "Escala Exponencial com **",
    "conceito_logica": "Operador de potência (**) para elevar valores",
    "boas_vindas_aria": "Na Fase 102 você usa ** para elevar um número a uma potência e ampliar a escala do núcleo.",
    "missoes": [
        {
            "titulo": "Calcular potencia_nucleo usando **",
            "objetivo": "Use ** no código e deixe potencia_nucleo >= 16.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Potência (**)",
                    "paragrafos": [
                        "Em Python, base ** expoente calcula a potência (por exemplo, 2 ** 4 significa 2 elevado à 4ª potência = 16).",
                        "É diferente de multiplicação simples: cresce rápido conforme o expoente aumenta.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use ** para calcular potencia_nucleo com valor final >= 16.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operador", "Utilize ** em uma expressão."],
                ["Resultado", "potencia_nucleo deve ser >= 16."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Potência exponencial calculada! Energia atual: {energia}.",
            "dicas": [
                "Experimente potencia_nucleo = 2 ** 4.",
                "2 ** 4 resulta em 16, e 2 ** 5 resulta em 32.",
                "Não confunda ** com * (multiplicação).",
            ],
        }
    ],
}