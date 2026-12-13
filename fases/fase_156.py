# -*- coding: utf-8 -*-
"""Fase 156 — Cidade 04 | Conceito: contar passos em laço while até limite."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    passos = env.get("passos_while_setor5")
    if tem_while and isinstance(passos, int) and not isinstance(passos, bool) and passos >= 4:
        return None
    if not tem_while:
        return "Use um laço while para contar passos_while_setor5."
    return "A variável passos_while_setor5 deve ser inteira e >= 4."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 156,
    "titulo": "Contador de Passos com while",
    "conceito_logica": "Contagem incremental em laço while até limite definido",
    "boas_vindas_aria": "Na Fase 156 você conta repetições em passos_while_setor5 dentro de um laço while.",
    "missoes": [
        {
            "titulo": "Contar passos_while_setor5 >= 4 com while",
            "objetivo": "Use while e deixe passos_while_setor5 inteiro >= 4.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Contagem em while",
                    "paragrafos": [
                        "Cada repetição de um while pode incrementar uma variável contadora.",
                        "Garanta que a condição do while avance até o encerramento do laço.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie passos_while_setor5 = 0, use while e termine com valor >= 4.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Utilize while."],
                ["Contador", "passos_while_setor5 inteiro >= 4."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Contagem em while concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com passos_while_setor5 = 0.",
                "Use while passos_while_setor5 < 4: e dentro faça passos_while_setor5 += 1.",
                "Ao final, passos_while_setor5 vale 4.",
            ],
        }
    ],
}