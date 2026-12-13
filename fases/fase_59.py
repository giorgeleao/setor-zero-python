# -*- coding: utf-8 -*-
"""Fase 59 — Cidade 02: Malha Conectada | Conceito: padrão acumulador dentro de laço."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    total = env.get("total_nos")
    if tem_for and isinstance(total, (int, float)) and not isinstance(total, bool) and total >= 10:
        return None
    if not tem_for:
        return "Use um laço for para acumular o valor em total_nos."
    return "A variável total_nos precisa chegar a pelo menos 10 após o laço."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 59,
    "titulo": "Acumulador de Nós Ativos",
    "conceito_logica": "Padrão acumulador em repetição",
    "boas_vindas_aria": "Na Fase 59 você aplica o padrão acumulador: somar valores repetidamente dentro de um laço.",
    "missoes": [
        {
            "titulo": "Acumular total_nos em um for",
            "objetivo": "Use for para acumular em total_nos um valor >= 10.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Acumulador",
                    "paragrafos": [
                        "Um acumulador começa em 0 antes do laço e vai somando parcelas a cada repetição.",
                        "É a base para somatórios, totais e médias em programação.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicialize total_nos = 0 e use um laço for para acumular pelo menos 10.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Repetição", "Utilize um laço for."],
                ["Acumulador", "total_nos deve terminar com valor >= 10."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Acumulador calibrado na rede! Energia atual: {energia}.",
            "dicas": [
                "Crie total_nos = 0 antes do for.",
                "Dentro do for, some valores em total_nos (por exemplo, total_nos += 5).",
                "Com range(3) e += 5, total_nos chega a 15.",
            ],
        }
    ],
}