# -*- coding: utf-8 -*-
"""Fase 160 — Cidade 04 | Conceito: consolidar bloco 151–160 com função, laço, if e print."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_func_ret = any(
        isinstance(no, ast.FunctionDef) and any(isinstance(sub, ast.Return) for sub in ast.walk(no))
        for no in ast.walk(arvore)
    )
    tem_loop = any(isinstance(no, (ast.For, ast.While)) for no in ast.walk(arvore))
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    tem_print = any(
        isinstance(no, ast.Expr)
        and isinstance(no.value, ast.Call)
        and isinstance(no.value.func, ast.Name)
        and no.value.func.id == "print"
        for no in ast.walk(arvore)
    )
    total = env.get("energia_setor5")
    if (
        tem_func_ret
        and tem_loop
        and tem_if
        and tem_print
        and isinstance(total, (int, float))
        and not isinstance(total, bool)
        and total >= 30
        and len(saida.strip()) > 0
    ):
        return None
    if not (tem_func_ret and tem_loop and tem_if):
        return "Combine função com return (def/return), laço (for/while) e decisão if."
    if not tem_print or len(saida.strip()) == 0:
        return "Exiba o resultado final com print(...)."
    return "Faça energia_setor5 atingir pelo menos 30."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 160,
    "titulo": "Síntese da Cidade 04 I",
    "conceito_logica": "Integração de função com return, laço, decisão (if) e saída (print)",
    "boas_vindas_aria": "Na Fase 160 você consolida o bloco unindo função com return, repetição, decisão e print() na Cidade 04.",
    "missoes": [
        {
            "titulo": "Consolidar energia_setor5 >= 30",
            "objetivo": "Use def + return, laço, if e print() para alcançar energia_setor5 >= 30.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Integração na Cidade 04",
                    "paragrafos": [
                        "Reunir função com retorno, laço, decisão e print() mantém a estrutura limpa mesmo com regras mais variadas.",
                        "Confira o valor final de energia_setor5 e a saída exibida.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use def + return, laço e if para alcançar energia_setor5 >= 30 e exiba com print().",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Inclua def + return, laço (for/while), if e print()."],
                ["Resultado", "energia_setor5 >= 30 e saída não vazia."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Bloco de 20 fases (141–160) concluído com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Defina energia_setor5 = 0, use for i in range(6): e if i >= 0: energia_setor5 += 5.",
                "Crie uma função com def e return, chame-a e use print(energia_setor5).",
                "Ao final, energia_setor5 chega a 30.",
            ],
        }
    ],
}