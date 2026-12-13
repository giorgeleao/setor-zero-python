# -*- coding: utf-8 -*-
"""Fase 70 — Cidade 02: Malha Conectada | Conceito: devolver valor de função com return."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_func_return = any(
        isinstance(no, ast.FunctionDef) and any(isinstance(sub, ast.Return) for sub in ast.walk(no))
        for no in ast.walk(arvore)
    )
    res = env.get("resultado")
    if tem_func_return and isinstance(res, (int, float)) and not isinstance(res, bool) and res >= 10:
        return None
    if not tem_func_return:
        return "Use return dentro de uma função def para devolver um valor."
    return "Chame a função e garanta que o valor retornado (em resultado) seja >= 10."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 70,
    "titulo": "Devolvendo Valor com return",
    "conceito_logica": "Retorno de valor em função com return",
    "boas_vindas_aria": "Na Fase 70 você usa return para a função devolver um resultado pronto para o resto do programa.",
    "missoes": [
        {
            "titulo": "Retornar valor numérico >= 10",
            "objetivo": "Crie uma função com return devolvendo um número >= 10 e chame a função.",
            "secoes": [
                {
                    "titulo": "Novo conceito: return",
                    "paragrafos": [
                        "O comando return envia um valor de volta de dentro da função para quem a chamou.",
                        "Quando a função é chamada, o valor devolvido fica acessível em resultado.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Declare uma função com def, use return com um número >= 10 e chame a função.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Retorno", "Use return dentro de uma função def."],
                ["Chamada", "Chame a função para que resultado seja >= 10."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Retorno de função validado! Energia atual: {energia}.",
            "dicas": [
                "Dentro de def ganho():, escreva return 25.",
                "Fora da função, chame ganho().",
                "Confira se o valor retornado é >= 10.",
            ],
        }
    ],
}