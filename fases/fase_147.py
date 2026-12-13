# -*- coding: utf-8 -*-
"""Fase 147 — Cidade 03 | Conceito: função com return calculando média."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_func_div_ret = any(
        isinstance(no, ast.FunctionDef)
        and any(isinstance(d, ast.BinOp) and isinstance(d.op, ast.Div) for d in ast.walk(no))
        and any(isinstance(r, ast.Return) for r in ast.walk(no))
        for no in ast.walk(arvore)
    )
    res = env.get("resultado")
    if tem_func_div_ret and isinstance(res, (int, float)) and not isinstance(res, bool) and res >= 15:
        return None
    if not tem_func_div_ret:
        return "Crie uma função com def que faça divisão (/) e devolva com return."
    return "Chame a função para que resultado seja >= 15."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 147,
    "titulo": "Função de Média com return",
    "conceito_logica": "Encapsular cálculo de média e retorno em função def",
    "boas_vindas_aria": "Na Fase 147 você cria uma função que calcula uma média e devolve o valor com return.",
    "missoes": [
        {
            "titulo": "Criar função com / e return >= 15",
            "objetivo": "Defina função com / e return (>= 15) e chame a função.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Média dentro de def",
                    "paragrafos": [
                        "Colocar o cálculo de média dentro de uma função deixa o código mais organizado e fácil de reutilizar.",
                        "Ao chamar a função, o retorno fica disponível em resultado.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma função com def que calcule uma média >= 15 usando / e return, e chame a função.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Função", "def deve conter / e return."],
                ["Resultado", "Chame a função para resultado >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Função de média executada! Energia atual: {energia}.",
            "dicas": [
                "Escreva def media_setor(): return (20 + 40) / 2.",
                "Fora da função, chame media_setor().",
                "(20 + 40) / 2 devolve 30 (>= 15).",
            ],
        }
    ],
}