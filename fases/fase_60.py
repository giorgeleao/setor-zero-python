# -*- coding: utf-8 -*-
"""Fase 60 — Cidade 02: Malha Conectada | Conceito: laço while e condição de parada."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    carga = env.get("carga")
    if tem_while and isinstance(carga, (int, float)) and not isinstance(carga, bool) and carga >= 50:
        return None
    if not tem_while:
        return "Use um laço while para repetir até atingir a meta."
    return "Garanta que a variável carga termine com valor >= 50 ao sair do while."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 60,
    "titulo": "Carregamento com while",
    "conceito_logica": "Laço condicional while até meta",
    "boas_vindas_aria": "Na Fase 60 você usa while para repetir enquanto uma condição for verdadeira até atingir a meta.",
    "missoes": [
        {
            "titulo": "Elevar carga com while",
            "objetivo": "Use while para fazer carga chegar a pelo menos 50 sem loop infinito.",
            "secoes": [
                {
                    "titulo": "Novo conceito: while",
                    "paragrafos": [
                        "O laço while repete enquanto a condição for verdadeira.",
                        "Sempre altere a variável da condição dentro do bloco para o laço terminar.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina carga = 0, use while carga < 50: e aumente carga dentro do laço.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Condicional", "Use um laço while."],
                ["Condição de parada", "A variável envolvida deve avançar até carga >= 50."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Meta da Fase 60 atingida com while! Energia atual: {energia}.",
            "dicas": [
                "Comece com carga = 0 antes do while.",
                "Escreva while carga < 50: e, dentro, aumente carga (ex.: carga += 10).",
                "Evite condições que nunca fiquem falsas.",
            ],
        }
    ],
}