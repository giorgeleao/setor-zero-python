# -*- coding: utf-8 -*-
"""Fase 111 — Cidade 03: Núcleo Violeta | Conceito: acumular parcela crescente dentro de while."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    total = env.get("pulso_acumulado")
    if tem_while and isinstance(total, (int, float)) and not isinstance(total, bool) and total >= 10:
        return None
    if not tem_while:
        return "Use um laço while para somar valores em pulso_acumulado."
    return "Faça pulso_acumulado chegar a pelo menos 10 ao sair do while."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 111,
    "titulo": "Acumulador Progressivo com while",
    "conceito_logica": "Soma incremental em laço while com passo variável",
    "boas_vindas_aria": "Na Fase 111 você faz um laço while somar parcelas que crescem a cada repetição.",
    "missoes": [
        {
            "titulo": "Acumular pulso_acumulado >= 10 com while",
            "objetivo": "Use while e deixe pulso_acumulado >= 10.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Parcela variável em while",
                    "paragrafos": [
                        "Em um laço while, você pode somar uma variável de passo que aumenta a cada rodada.",
                        "Lembre-se de atualizar tanto o acumulador quanto a variável de controle do laço.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie pulso_acumulado = 0 e passo = 1, use while e termine com pulso_acumulado >= 10.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Utilize while no código."],
                ["Meta", "pulso_acumulado >= 10."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Pulso acumulado com while! Energia atual: {energia}.",
            "dicas": [
                "Comece com pulso_acumulado = 0 e passo = 1.",
                "Use while passo <= 5: e dentro faça pulso_acumulado += passo e passo += 1.",
                "1 + 2 + 3 + 4 + 5 resulta em 15 (>= 10).",
            ],
        }
    ],
}