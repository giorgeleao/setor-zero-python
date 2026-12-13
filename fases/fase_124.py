# -*- coding: utf-8 -*-
"""Fase 124 — Cidade 03: Núcleo Violeta | Conceito: passo maior que 1 dentro de laço while."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    carga = env.get("carga_passos")
    if tem_while and isinstance(carga, (int, float)) and not isinstance(carga, bool) and carga >= 20:
        return None
    if not tem_while:
        return "Use um laço while para aumentar carga_passos."
    return "A variável carga_passos deve atingir >= 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 124,
    "titulo": "Avanço em Saltos com while",
    "conceito_logica": "Incremento com passo maior que 1 em repetição while",
    "boas_vindas_aria": "Na Fase 124 você avança de 5 em 5 dentro de um laço while até atingir a meta.",
    "missoes": [
        {
            "titulo": "Elevar carga_passos >= 20 com while",
            "objetivo": "Use while e incremente carga_passos até >= 20.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Incremento em saltos",
                    "paragrafos": [
                        "Nem todo contador sobe de 1 em 1: somar += 4 ou += 5 reduz o número de voltas do laço.",
                        "Confira a condição do while para parar no ponto desejado.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie carga_passos = 0, use while e some até carga_passos >= 20.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Utilize while."],
                ["Meta", "carga_passos >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Avanço em saltos concluído! Energia atual: {energia}.",
            "dicas": [
                "Comece com carga_passos = 0.",
                "Use while carga_passos < 20: e dentro faça carga_passos += 5.",
                "0 -> 5 -> 10 -> 15 -> 20.",
            ],
        }
    ],
}