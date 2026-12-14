# -*- coding: utf-8 -*-
"""Fase 287 — Cidade 06 | Conceito: função com return combinando divisão e soma."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_func_ret = any(
        isinstance(no, ast.FunctionDef)
        and any(isinstance(d, ast.BinOp) and isinstance(d.op, (ast.Div, ast.FloorDiv)) for d in ast.walk(no))
        and any(isinstance(a, ast.BinOp) and isinstance(a.op, ast.Add) for a in ast.walk(no))
        and any(isinstance(r, ast.Return) for r in ast.walk(no))
        for no in ast.walk(arvore)
    )
    res = env.get("resultado")
    if tem_func_ret and isinstance(res, (int, float)) and not isinstance(res, bool) and res >= 18:
        return None
    if not tem_func_ret:
        return "Crie uma função com def que combine divisão (/ ou //) e + e devolva com return."
    return "Chame a função para que resultado seja >= 18."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 287,
    "titulo": "Função com Divisão e Soma",
    "conceito_logica": "Função com def e return combinando divisão e adição",
    "boas_vindas_aria": "Na Fase 287 você cria uma função que combina divisão e soma e devolve com return.",
    "missoes": [
        {
            "titulo": "Criar função com divisão, + e return >= 18",
            "objetivo": "Defina função com divisão, + e return (>= 18) e chame a função.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Divisão e soma dentro de def",
                    "paragrafos": [
                        "Combinar divisão e soma dentro de def permite reduzir uma leitura e somar um bônus em seguida.",
                        "Chame a função para obter o retorno em resultado.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma função com def usando divisão e +, retorne valor >= 18 e chame a função.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Função", "def deve conter divisão (/ ou //), + e return."],
                ["Resultado", "Chame a função para resultado >= 18."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Função com divisão e soma executada! Energia atual: {energia}.",
            "dicas": [
                "Escreva def calibrar_setor6(): return (40 / 2) + 5.",
                "Fora da função, chame calibrar_setor6().",
                "20 + 5 devolve 25 (>= 18).",
            ],
        }
    ],
}