# -*- coding: utf-8 -*-
"""Fase 164 — Cidade 05 | Conceito: acumular o dobro de cada passo em laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_mult = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mult) for no in ast.walk(arvore))
    soma = env.get("soma_dobros")
    if tem_for and tem_mult and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 12:
        return None
    if not (tem_for and tem_mult):
        return "Use for e multiplicação (*) para somar o dobro dos valores em soma_dobros."
    return "Faça soma_dobros chegar a pelo menos 12."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 164,
    "titulo": "Acumulador de Dobros em for",
    "conceito_logica": "Transformar cada item com multiplicação antes de acumular em for",
    "boas_vindas_aria": "Na Fase 164 você calcula o dobro de cada valor dentro do for e acumula em soma_dobros.",
    "missoes": [
        {
            "titulo": "Acumular soma_dobros >= 12 com for e *",
            "objetivo": "Use for e * para acumular soma_dobros >= 12.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Transformar antes de somar",
                    "paragrafos": [
                        "Dentro de um for, você pode multiplicar o item atual por um fator antes de somá-lo ao acumulador.",
                        "Assim você acumula uma grandeza transformada a cada passo.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_dobros = 0, use for e * e termine com soma_dobros >= 12.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e *."],
                ["Meta", "soma_dobros >= 12."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Soma de dobros concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_dobros = 0.",
                "Use for i in range(1, 5): e dentro faça soma_dobros += i * 2.",
                "2 + 4 + 6 + 8 resulta em 20 (>= 12).",
            ],
        }
    ],
}