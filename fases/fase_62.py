# -*- coding: utf-8 -*-
"""Fase 62 — Cidade 02: Malha Conectada | Conceito: condição composta com and."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_and = any(isinstance(no, ast.BoolOp) and isinstance(no.op, ast.And) for no in ast.walk(arvore))
    liberado = env.get("liberado")
    if tem_and and isinstance(liberado, bool) and liberado is True:
        return None
    if not tem_and:
        return "Use o operador lógico and para exigir duas condições verdadeiras ao mesmo tempo."
    return "A variável liberado precisa ficar True quando ambas as condições forem satisfeitas."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 62,
    "titulo": "Trava Dupla com and",
    "conceito_logica": "Operador lógico and (ambas as condições verdadeiras)",
    "boas_vindas_aria": "Na Fase 62 você usa and para exigir que duas regras sejam verdadeiras juntas antes de liberar a malha.",
    "missoes": [
        {
            "titulo": "Validar regra dupla com and",
            "objetivo": "Use and em uma expressão ou if para definir liberado = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Operador and",
                    "paragrafos": [
                        "A expressão A and B só é verdadeira quando A e B forem verdadeiros ao mesmo tempo.",
                        "Se qualquer uma das partes falhar, o resultado vira falso.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie duas variáveis de verificação, use and e faça liberado receber True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operador", "Inclua uma operação lógica com and."],
                ["Resultado", "liberado deve terminar com valor booleano True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Trava dupla liberada com and! Energia atual: {energia}.",
            "dicas": [
                "Defina duas variáveis, como tensao = 220 e chave = 1.",
                "Escreva liberado = (tensao >= 110) and (chave == 1) ou use dentro de if.",
                "Confira se ambos os lados do and são verdadeiros.",
            ],
        }
    ],
}