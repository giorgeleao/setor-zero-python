# -*- coding: utf-8 -*-
"""Fase 136 — Cidade 04 | Conceito: laço while com decremento até limite mínimo."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    tem_sub = any(
        (isinstance(no, ast.AugAssign) and isinstance(no.op, ast.Sub))
        or (isinstance(no, ast.BinOp) and isinstance(no.op, ast.Sub))
        for no in ast.walk(arvore)
    )
    nivel = env.get("nivel_reduzido")
    if tem_while and tem_sub and isinstance(nivel, (int, float)) and not isinstance(nivel, bool) and 0 <= nivel <= 10:
        return None
    if not (tem_while and tem_sub):
        return "Use while com subtração (- ou -=) para reduzir nivel_reduzido."
    return "Faça nivel_reduzido terminar entre 0 e 10."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 136,
    "titulo": "Redução Progressiva com while",
    "conceito_logica": "Laço while decrescente até atingir limite mínimo",
    "boas_vindas_aria": "Na Fase 136 você reduz um valor dentro de um while até chegar à faixa de 0 a 10.",
    "missoes": [
        {
            "titulo": "Reduzir nivel_reduzido com while",
            "objetivo": "Use while e subtração para deixar nivel_reduzido entre 0 e 10.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Redução até patamar",
                    "paragrafos": [
                        "Um laço while pode diminuir uma variável em passos maiores que 1 até ela entrar no patamar desejado.",
                        "Confira a condição para o laço parar no ponto certo.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie nivel_reduzido > 10, use while com subtração e termine entre 0 e 10.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use while e subtração."],
                ["Resultado", "nivel_reduzido entre 0 e 10."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Redução progressiva concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com nivel_reduzido = 20.",
                "Use while nivel_reduzido > 10: e dentro faça nivel_reduzido -= 2.",
                "Quando parar em 10, o valor está entre 0 e 10.",
            ],
        }
    ],
}