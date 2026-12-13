# -*- coding: utf-8 -*-
"""Fase 165 — Cidade 04 | Conceito: contagem regressiva de 1 em 1 em laço while."""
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
    cont = env.get("contagem_regressiva")
    if tem_while and tem_sub and isinstance(cont, int) and not isinstance(cont, bool) and cont <= 2:
        return None
    if not (tem_while and tem_sub):
        return "Use while com subtração (- ou -=) para fazer contagem regressiva."
    return "A variável contagem_regressiva deve ser inteira e <= 2 ao final."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 165,
    "titulo": "Contagem Regressiva com while",
    "conceito_logica": "Decremento unitário (-= 1) em laço while até limite",
    "boas_vindas_aria": "Na Fase 165 você faz contagem_regressiva cair de 1 em 1 dentro de um laço while.",
    "missoes": [
        {
            "titulo": "Reduzir contagem_regressiva até <= 2 com while",
            "objetivo": "Use while e subtração para deixar contagem_regressiva <= 2.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Decremento em while",
                    "paragrafos": [
                        "Em vez de subir de 0 até um limite, um laço while pode começar alto e diminuir com -= 1.",
                        "A condição do while define até quando a contagem deve cair.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie contagem_regressiva = 6, use while e -= 1 até chegar a 2.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use while e subtração."],
                ["Resultado", "contagem_regressiva inteiro <= 2."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Contagem regressiva concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com contagem_regressiva = 6.",
                "Use while contagem_regressiva > 2: e dentro faça contagem_regressiva -= 1.",
                "Quando parar, contagem_regressiva vale 2.",
            ],
        }
    ],
}