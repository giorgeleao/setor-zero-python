# -*- coding: utf-8 -*-
"""Fase 130 — Cidade 03: Núcleo Violeta | Conceito: encerrar Cidade 03 unindo def/return, laço, if e print."""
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
    nucleo = env.get("nucleo_violeta_final")
    if (
        tem_func_ret
        and tem_loop
        and tem_if
        and tem_print
        and isinstance(nucleo, (int, float))
        and not isinstance(nucleo, bool)
        and nucleo >= 30
        and len(saida.strip()) > 0
    ):
        return None
    if not (tem_func_ret and tem_loop and tem_if):
        return "Combine função com return (def/return), laço (for/while) e decisão if."
    if not tem_print or len(saida.strip()) == 0:
        return "Exiba o encerramento com print(...)."
    return "Faça nucleo_violeta_final atingir pelo menos 30."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 15


FASE = {
    "numero": 130,
    "titulo": "Encerramento do Núcleo Violeta",
    "conceito_logica": "Integração de função com return, laço, decisão (if) e saída (print)",
    "boas_vindas_aria": "Na Fase 130 você fecha a Cidade 03 unindo função com return, repetição, decisão e print().",
    "missoes": [
        {
            "titulo": "Consolidar nucleo_violeta_final >= 30",
            "objetivo": "Use def + return, laço, if e print() com nucleo_violeta_final >= 30.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Fechamento de setor",
                    "paragrafos": [
                        "Encerrar um setor integrando função com retorno, laço, decisão e print() consolida os fundamentos da lógica.",
                        "Confira cada etapa para garantir resultado >= 30 e saída exibida.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use def + return, laço e if para alcançar nucleo_violeta_final >= 30 e exiba com print().",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Inclua def + return, laço (for/while), if e print()."],
                ["Resultado", "nucleo_violeta_final >= 30 e saída não vazia."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Núcleo Violeta encerrado com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Defina nucleo_violeta_final = 0, use for i in range(6): e if i >= 0: nucleo_violeta_final += 5.",
                "Crie uma função com def e return, chame-a e use print(nucleo_violeta_final).",
                "Ao final, nucleo_violeta_final chega a 30.",
            ],
        }
    ],
}