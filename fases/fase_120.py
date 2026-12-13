# -*- coding: utf-8 -*-
"""Fase 120 — Cidade 03: Núcleo Violeta | Conceito: consolidar função com return, laço, if e print."""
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
    total = env.get("carga_violeta")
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
        return "Combine função com return (def/return), um laço (for/while) e uma decisão if."
    if not tem_print or len(saida.strip()) == 0:
        return "Exiba o resultado final com print(...)."
    return "Faça carga_violeta atingir pelo menos 30."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 120,
    "titulo": "Síntese do Núcleo Violeta II",
    "conceito_logica": "Integração de função com return, laço, decisão (if) e saída (print)",
    "boas_vindas_aria": "Na Fase 120 você consolida função com return, repetição, decisão e print() no Núcleo Violeta.",
    "missoes": [
        {
            "titulo": "Consolidar carga_violeta >= 30",
            "objetivo": "Use def + return, laço, if e print() para alcançar carga_violeta >= 30.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Integração com retorno",
                    "paragrafos": [
                        "Unir função com return, repetição, decisão e print() estrutura programas claros e fáceis de manter.",
                        "Teste cada etapa para garantir que o valor final atinja a meta.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use def + return, laço e if para chegar a carga_violeta >= 30 e exiba uma saída com print().",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Inclua def + return, laço (for/while), if e print()."],
                ["Resultado", "carga_violeta >= 30 e saída não vazia."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Bloco 111–120 concluído com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Defina carga_violeta = 0, use for i in range(6): e if i >= 0: carga_violeta += 5.",
                "Crie uma função com def e return, chame-a e use print(carga_violeta).",
                "Ao final, carga_violeta chega a 30.",
            ],
        }
    ],
}