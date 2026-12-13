# -*- coding: utf-8 -*-
"""Fase 217 — Cidade 05 | Conceito: função com return combinando multiplicação e soma."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_func_ret = any(
        isinstance(no, ast.FunctionDef)
        and any(isinstance(m, ast.BinOp) and isinstance(m.op, ast.Mult) for m in ast.walk(no))
        and any(isinstance(a, ast.BinOp) and isinstance(a.op, ast.Add) for a in ast.walk(no))
        and any(isinstance(r, ast.Return) for r in ast.walk(no))
        for no in ast.walk(arvore)
    )
    res = env.get("resultado")
    if tem_func_ret and isinstance(res, (int, float)) and not isinstance(res, bool) and res >= 20:
        return None
    if not tem_func_ret:
        return "Crie uma função com def que combine * e + e devolva com return."
    return "Chame a função para que resultado seja >= 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 217,
    "titulo": "Função com Produto e Soma",
    "conceito_logica": "Função com def e return combinando multiplicação e adição",
    "boas_vindas_aria": "Na Fase 217 você cria uma função que combina multiplicação e soma e devolve com return.",
    "missoes": [
        {
            "titulo": "Criar função com *, + e return >= 20",
            "objetivo": "Defina função com *, + e return (>= 20) e chame a função.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Produto + soma em função",
                    "paragrafos": [
                        "Encapsular uma expressão com * e + dentro de def facilita reutilizar fórmulas escalonadas.",
                        "Chame a função para obter o retorno em resultado.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma função com def usando * e +, retorne valor >= 20 e chame a função.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Função", "def deve conter *, + e return."],
                ["Resultado", "Chame a função para resultado >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Função com produto e soma executada! Energia atual: {energia}.",
            "dicas": [
                "Escreva def calcular_setor7(): return 6 * 4 + 2.",
                "Fora da função, chame calcular_setor7().",
                "6 * 4 + 2 devolve 26 (>= 20).",
            ],
        }
    ],
}