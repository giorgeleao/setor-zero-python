# -*- coding: utf-8 -*-
"""Fase 258 — Cidade 06 | Conceito: função com return calculando multiplicação."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_func_mult_ret = any(
        isinstance(no, ast.FunctionDef)
        and any(isinstance(m, ast.BinOp) and isinstance(m.op, ast.Mult) for m in ast.walk(no))
        and any(isinstance(r, ast.Return) for r in ast.walk(no))
        for no in ast.walk(arvore)
    )
    res = env.get("resultado")
    if tem_func_mult_ret and isinstance(res, (int, float)) and not isinstance(res, bool) and res >= 20:
        return None
    if not tem_func_mult_ret:
        return "Crie uma função com def que use multiplicação (*) e devolva com return."
    return "Chame a função para que resultado seja >= 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 258,
    "titulo": "Função Multiplicadora na Cidade 06",
    "conceito_logica": "Encapsular multiplicação (*) e retorno em função def",
    "boas_vindas_aria": "Na Fase 258 você cria uma função com multiplicação e return para calcular o produto na Cidade 06.",
    "missoes": [
        {
            "titulo": "Criar função com * e return >= 20",
            "objetivo": "Defina função com * e return (>= 20) e chame a função.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Produto em função no Setor 6",
                    "paragrafos": [
                        "Encapsular uma multiplicação dentro de def evita repetir fórmulas em vários trechos do código.",
                        "Chame a função para obter o retorno em resultado.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma função com def que use * e return (>= 20) e chame a função.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Função", "def deve conter * e return."],
                ["Resultado", "Chame a função para resultado >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Função multiplicadora na Cidade 06 executada! Energia atual: {energia}.",
            "dicas": [
                "Escreva def multiplicar_setor6(): return 7 * 4.",
                "Fora da função, chame multiplicar_setor6().",
                "7 * 4 devolve 28 (>= 20).",
            ],
        }
    ],
}