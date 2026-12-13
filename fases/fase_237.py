# -*- coding: utf-8 -*-
"""Fase 237 — Cidade 05 | Conceito: função com return combinando subtração e multiplicação."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_func_ret = any(
        isinstance(no, ast.FunctionDef)
        and any(isinstance(s, ast.BinOp) and isinstance(s.op, ast.Sub) for s in ast.walk(no))
        and any(isinstance(m, ast.BinOp) and isinstance(m.op, ast.Mult) for m in ast.walk(no))
        and any(isinstance(r, ast.Return) for r in ast.walk(no))
        for no in ast.walk(arvore)
    )
    res = env.get("resultado")
    if tem_func_ret and isinstance(res, (int, float)) and not isinstance(res, bool) and res >= 18:
        return None
    if not tem_func_ret:
        return "Crie uma função com def que combine - e * e devolva com return."
    return "Chame a função para que resultado seja >= 18."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 237,
    "titulo": "Função com Subtração e Produto",
    "conceito_logica": "Função com def e return combinando subtração e multiplicação",
    "boas_vindas_aria": "Na Fase 237 você cria uma função que combina subtração e multiplicação e devolve com return.",
    "missoes": [
        {
            "titulo": "Criar função com -, * e return >= 18",
            "objetivo": "Defina função com -, * e return (>= 18) e chame a função.",
            "secoes": [
                {
                    "titulo": "Novo conceito: - e * dentro de def",
                    "paragrafos": [
                        "Encapsular subtração e multiplicação dentro de def permite calcular ajustes escalonados com clareza.",
                        "Chame a função para obter o retorno em resultado.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma função com def usando - e *, retorne valor >= 18 e chame a função.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Função", "def deve conter -, * e return."],
                ["Resultado", "Chame a função para resultado >= 18."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Função com subtração e produto executada! Energia atual: {energia}.",
            "dicas": [
                "Escreva def calcular_ajuste5(): return (10 - 4) * 4.",
                "Fora da função, chame calcular_ajuste5().",
                "(10 - 4) * 4 devolve 24 (>= 18).",
            ],
        }
    ],
}