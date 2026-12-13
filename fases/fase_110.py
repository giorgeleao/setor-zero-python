# -*- coding: utf-8 -*-
"""Fase 110 — Cidade 03: Núcleo Violeta | Conceito: consolidar função, repetição, condição e print."""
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
    total = env.get("energia_violeta")
    if (
        tem_func
        and tem_loop
        and tem_if
        and tem_print
        and isinstance(total, (int, float))
        and not isinstance(total, bool)
        and total >= 25
        and len(saida.strip()) > 0
    ):
        return None
    if not (tem_func and tem_loop and tem_if):
        return "Combine função (def), um laço (for/while) e uma decisão if."
    if not tem_print or len(saida.strip()) == 0:
        return "Exiba o resultado com print(...)."
    return "Faça energia_violeta atingir pelo menos 25."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 110,
    "titulo": "Síntese do Núcleo Violeta I",
    "conceito_logica": "Integração de função (def), laço, decisão (if) e saída (print)",
    "boas_vindas_aria": "Na Fase 110 você fecha o primeiro bloco da Cidade 03 unindo função, repetição, decisão e print().",
    "missoes": [
        {
            "titulo": "Consolidar energia_violeta >= 25",
            "objetivo": "Use def, laço, if e print() para alcançar energia_violeta >= 25.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Síntese de lógica",
                    "paragrafos": [
                        "Reunir função, laço, decisão e print() mostra que você já controla o fluxo do programa em diferentes situações.",
                        "Mantenha cada bloco organizado e testado.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use def, um laço e if para chegar a energia_violeta >= 25 e exiba saída com print().",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Inclua def, laço (for/while), if e print()."],
                ["Resultado", "energia_violeta >= 25 e saída não vazia."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Bloco 101–110 concluído com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Defina energia_violeta = 0, use for i in range(5): e if i >= 0: energia_violeta += 5.",
                "Crie uma função com def e chame-a, além de chamar print(energia_violeta).",
                "Ao final, energia_violeta chega a 25.",
            ],
        }
    ],
}