# -*- coding: utf-8 -*-
"""Fase 206 — Cidade 05 | Conceito: laço while com variável de passo."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    total = env.get("acumulo_passo7")
    if tem_while and isinstance(total, (int, float)) and not isinstance(total, bool) and total >= 20:
        return None
    if not tem_while:
        return "Use um laço while para acumular acumulo_passo7."
    return "Faça acumulo_passo7 atingir pelo menos 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 206,
    "titulo": "Passo em Variável no while",
    "conceito_logica": "Incremento por variável de passo dentro de repetição while",
    "boas_vindas_aria": "Na Fase 206 você usa uma variável de passo dentro de um while para acumular acumulo_passo7.",
    "missoes": [
        {
            "titulo": "Elevar acumulo_passo7 >= 20 com while",
            "objetivo": "Use while e uma variável de passo para deixar acumulo_passo7 >= 20.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Passo armazenado em variável",
                    "paragrafos": [
                        "Guardar o tamanho do passo em uma variável facilita alterar o ritmo do avanço sem caçar números soltos no laço.",
                        "Garanta que acumulo_passo7 chegue a pelo menos 20.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma variável de passo, inicie acumulo_passo7 = 0, use while e acumule >= 20.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Utilize while."],
                ["Meta", "acumulo_passo7 >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Passo em variável concluído! Energia atual: {energia}.",
            "dicas": [
                "Defina passo = 5 e acumulo_passo7 = 0.",
                "Use while acumulo_passo7 < 20: e dentro faça acumulo_passo7 += passo.",
                "0 -> 5 -> 10 -> 15 -> 20.",
            ],
        }
    ],
}