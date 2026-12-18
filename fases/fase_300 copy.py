# -*- coding: utf-8 -*-
"""Fase 300 — Cidade 06 | Conceito: encerrar Cidade 06 unindo def/return, laço, if e print."""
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
    nucleo = env.get("nucleo_setor6_encerramento")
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
        return "Exiba o encerramento da Cidade 06 com print(...)."
    return "Faça nucleo_setor6_encerramento atingir pelo menos 30."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 20


FASE = {
    "numero": 300,
    "titulo": "Encerramento da Cidade 06 (Fase 300)",
    "conceito_logica": "Integração de função com return, laço, decisão (if) e saída (print)",
    "boas_vindas_aria": "Fase 300! Você encerra a Cidade 06 unindo função com return, repetição, decisão e print().",
    "missoes": [
        {
            "titulo": "Consolidar nucleo_setor6_encerramento >= 30 na Fase 300",
            "objetivo": "Use def + return, laço, if e print() com nucleo_setor6_encerramento >= 30.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Fechamento completo da Cidade 06",
                    "paragrafos": [
                        "Encerrar a Cidade 06 reunindo função com retorno, repetição, decisão e print() consolida todo o setor.",
                        "Verifique se nucleo_setor6_encerramento chega a >= 30 e imprime uma saída clara.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use def + return, laço e if para alcançar nucleo_setor6_encerramento >= 30 e exiba com print().",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Inclua def + return, laço (for/while), if e print()."],
                ["Resultado", "nucleo_setor6_encerramento >= 30 e saída não vazia."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Cidade 06 concluída com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Defina nucleo_setor6_encerramento = 0, use for i in range(6): e if i >= 0: nucleo_setor6_e += 5 (nucleo_setor6_encerramento += 5).",
                "Crie uma função com def e return, chame-a e use print(nucleo_setor6_encerramento).",
                "Ao final, nucleo_setor6_encerramento chega a 30.",
            ],
        }
    ],
}