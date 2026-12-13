# -*- coding: utf-8 -*-
"""Fase 96 — Cidade 02: Malha Conectada | Conceito: comparar três valores para achar o maior."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    ifs = [no for no in ast.walk(arvore) if isinstance(no, ast.If)]
    maior = env.get("maior_tres")
    if len(ifs) >= 2 and isinstance(maior, (int, float)) and not isinstance(maior, bool) and maior >= 20:
        return None
    if len(ifs) < 2:
        return "Use pelo menos dois blocos if para comparar os três valores e achar maior_tres."
    return "A variável maior_tres deve existir e valer >= 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 96,
    "titulo": "Maior Entre Três Estações",
    "conceito_logica": "Seleção do maior valor entre três variáveis com if",
    "boas_vindas_aria": "Na Fase 96 você compara três estações da malha para descobrir qual apresenta o maior valor.",
    "missoes": [
        {
            "titulo": "Encontrar maior_tres entre três valores",
            "objetivo": "Use três valores, pelo menos 2 blocos if e defina maior_tres >= 20.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Comparar três itens",
                    "paragrafos": [
                        "Uma técnica simples é assumir o primeiro valor como maior_tres e testar os outros dois com if.",
                        "Cada if atualiza maior_tres se encontrar um número maior.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina três valores, use if para atualizar maior_tres e termine com maior_tres >= 20.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Decisões", "Utilize ao menos 2 blocos if."],
                ["Resultado", "maior_tres deve ser >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Maior valor entre três estações encontrado! Energia atual: {energia}.",
            "dicas": [
                "Crie e1 = 12, e2 = 25 e e3 = 18.",
                "Comece com maior_tres = e1 e use if e2 > maior_tres: maior_tres = e2.",
                "Repita a lógica com if e3 > maior_tres: maior_tres = e3.",
            ],
        }
    ],
}