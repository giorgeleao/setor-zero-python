# -*- coding: utf-8 -*-
"""Fase 90 — Cidade 02: Malha Conectada | Conceito: consolidar repetição, condição, função e print."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_func = any(isinstance(no, ast.FunctionDef) for no in ast.walk(arvore))
    tem_loop = any(isinstance(no, (ast.For, ast.While)) for no in ast.walk(arvore))
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    tem_print = any(
        isinstance(no, ast.Expr)
        and isinstance(no.value, ast.Call)
        and isinstance(no.value.func, ast.Name)
        and no.value.func.id == "print"
        for no in ast.walk(arvore)
    )
    score = env.get("score_malha")
    if (
        tem_func
        and tem_loop
        and tem_if
        and tem_print
        and isinstance(score, (int, float))
        and not isinstance(score, bool)
        and score >= 20
        and len(saida.strip()) > 0
    ):
        return None
    if not (tem_func and tem_loop and tem_if):
        return "Combine def, um laço (for/while) e uma condição if na sua solução."
    if not tem_print or len(saida.strip()) == 0:
        return "Use print(...) para exibir o resultado final."
    return "Faça score_malha atingir pelo menos 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 90,
    "titulo": "Consolidação na Malha Conectada",
    "conceito_logica": "Integração de função (def), laço, decisão (if) e saída (print)",
    "boas_vindas_aria": "Na Fase 90 você reúne função, laço, decisão e print() para fechar os anos 80 da Cidade 02!",
    "missoes": [
        {
            "titulo": "Integrar função, laço, if e print",
            "objetivo": "Use def, laço, if e print() com score_malha >= 20.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Arquitetura em blocos",
                    "paragrafos": [
                        "Dividir o raciocínio em blocos bem definidos (função, repetição, decisão e saída) torna o código mais legível.",
                        "Cada peça cumpre um papel claro na execução.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use def, um laço e if para alcançar score_malha >= 20 e exiba uma saída com print().",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Inclua def, laço (for/while), if e print()."],
                ["Resultado", "score_malha >= 20 e saída não vazia."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Fase 90 concluída com excelência! Energia atual: {energia}.",
            "dicas": [
                "Defina score_malha = 0, use for i in range(5): e if i >= 1: score_malha += 5.",
                "Crie uma função com def e chame-a, além de usar print(score_malha).",
                "Verifique se score_malha chega a 20.",
            ],
        }
    ],
}