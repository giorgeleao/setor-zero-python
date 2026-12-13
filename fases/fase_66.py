# -*- coding: utf-8 -*-
"""Fase 66 — Cidade 02: Malha Conectada | Conceito: encontrar o maior valor em sequência."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    maior = env.get("maior_pico")
    if tem_if and isinstance(maior, (int, float)) and not isinstance(maior, bool) and maior >= 15:
        return None
    if not tem_if:
        return "Use uma comparação com if para atualizar maior_pico quando encontrar um valor maior."
    return "A variável maior_pico precisa existir e ser >= 15 ao final."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 66,
    "titulo": "Pico Máximo da Malha",
    "conceito_logica": "Rastreamento de maior valor com comparação",
    "boas_vindas_aria": "Na Fase 66 você aprende a guardar o maior valor encontrado até o momento — clássico em medições e rankings.",
    "missoes": [
        {
            "titulo": "Registrar maior_pico",
            "objetivo": "Use if para atualizar maior_pico e deixe maior_pico >= 15.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Maior valor",
                    "paragrafos": [
                        "Para descobrir o maior valor, mantemos uma variável com o recorde atual.",
                        "Sempre que surge um valor maior que o recorde, substituímos o recorde.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina um valor inicial em maior_pico, teste uma leitura maior com if e termine com maior_pico >= 15.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Decisão", "Use if para comparar e atualizar o maior."],
                ["Resultado", "maior_pico deve valer >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Maior pico registrado na malha! Energia atual: {energia}.",
            "dicas": [
                "Comece com maior_pico = 10 e uma leitura leitura = 25.",
                "Use if leitura > maior_pico: e dentro faça maior_pico = leitura.",
                "Confira se maior_pico fica com valor >= 15.",
            ],
        }
    ],
}