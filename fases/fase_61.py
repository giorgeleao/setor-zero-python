# -*- coding: utf-8 -*-
"""Fase 61 — Cidade 02: Malha Conectada | Conceito: contador condicional com += 1."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    contador = env.get("nos_ativos")
    if tem_for and tem_if and isinstance(contador, int) and not isinstance(contador, bool) and contador >= 2:
        return None
    if not tem_for or not tem_if:
        return "Combine um laço for com uma condição if para contar apenas os nós que atendem ao critério."
    return "A variável nos_ativos precisa contar pelo menos 2 ocorrências válidas."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 61,
    "titulo": "Contador de Nós Válidos",
    "conceito_logica": "Contador condicional com += 1 dentro de if",
    "boas_vindas_aria": "Na Fase 61 você junta for e if para contar só o que passa no filtro — ótimo para estatísticas e apurações.",
    "missoes": [
        {
            "titulo": "Contar nos_ativos com condição",
            "objetivo": "Use for e if para incrementar nos_ativos em pelo menos 2 unidades.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Contador condicional",
                    "paragrafos": [
                        "Enquanto o acumulador soma valores variados, o contador costuma somar +1 cada vez que algo acontece.",
                        "Colocar += 1 dentro de um if faz a contagem acontecer só quando a condição é verdadeira.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie nos_ativos = 0, percorra um range e some 1 em nos_ativos quando uma condição for verdadeira (meta >= 2).",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e if no código."],
                ["Contador", "nos_ativos deve ser inteiro >= 2 ao final."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Contagem condicional concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com nos_ativos = 0 antes do for.",
                "Dentro de for i in range(5):, use um if i >= 2: e faça nos_ativos += 1.",
                "Com i de 0 a 4, i >= 2 acontece 3 vezes.",
            ],
        }
    ],
}