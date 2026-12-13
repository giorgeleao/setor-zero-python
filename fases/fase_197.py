# -*- coding: utf-8 -*-
"""Fase 197 — Cidade 04 | Conceito: função com return usando divisão (/)."""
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
    if tem_func_div_ret and isinstance(res, (int, float)) and not isinstance(res, bool) and res >= 10:
        return None
    if not tem_func_div_ret:
        return "Crie uma função com def que use divisão (/) e devolva com return."
    return "Chame a função para que resultado seja >= 10."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 197,
    "titulo": "Função Divisora com return",
    "conceito_logica": "Encapsular divisão e retorno em função def",
    "boas_vindas_aria": "Na Fase 197 você cria uma função que divide valores e devolve o resultado com return.",
    "missoes": [
        {
            "titulo": "Criar função com / e return >= 10",
            "objetivo": "Defina função com / e return (>= 10) e chame a função.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Divisão dentro de def",
                    "paragrafos": [
                        "Encapsular uma divisão dentro de def evita repetir fórmulas em vários lugares.",
                        "Ao chamar a função, o retorno fica disponível em resultado.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma função com def que use / e return (>= 10) e chame a função.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Função", "def deve conter / e return."],
                ["Resultado", "Chame a função para resultado >= 10."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Função divisora executada! Energia atual: {energia}.",
            "dicas": [
                "Escreva def dividir_carga(): return 50 / 2.",
                "Fora da função, chame dividir_carga().",
                "50 / 2 devolve 25 (>= 10).",
            ],
        }
    ],
}