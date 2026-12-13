# -*- coding: utf-8 -*-
"""Fase 52 — Cidade 02: Malha Conectada | Conceito: contas aritméticas com variáveis."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    usou_soma = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Add) for no in ast.walk(arvore))
    carga = env.get("carga_total")
    if isinstance(carga, (int, float)) and not isinstance(carga, bool) and carga >= 25 and usou_soma:
        return None
    if not usou_soma:
        return "Use uma operação de soma (+) para calcular carga_total a partir de valores ou variáveis."
    return "A variável carga_total precisa resultar em um valor de pelo menos 25."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 52,
    "titulo": "Soma de Cargas da Rede",
    "conceito_logica": "Operadores aritméticos e combinação de valores",
    "boas_vindas_aria": "Na Fase 52 você combina valores com soma (+) para calcular a carga total da malha.",
    "missoes": [
        {
            "titulo": "Calcular carga_total",
            "objetivo": "Calcule carga_total usando soma (+) com resultado maior ou igual a 25.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Expressões numéricas",
                    "paragrafos": [
                        "Você pode somar números diretamente ou combinar variáveis numéricas usando +.",
                        "O resultado da conta é guardado na variável à esquerda de =.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Guarde em carga_total o resultado de uma soma que dê pelo menos 25.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Soma", "Inclua ao menos uma soma (+) na construção de carga_total."],
                ["Resultado", "carga_total deve valer >= 25 ao final."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Carga total calculada na Malha Conectada! Energia atual: {energia}.",
            "dicas": [
                "Crie variáveis ou use números somados com +.",
                "Verifique se o resultado final em carga_total chega a 25 ou mais.",
                "Exemplo de estrutura: a = 15 / b = 15 / carga_total = a + b",
            ],
        }
    ],
}