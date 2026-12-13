# -*- coding: utf-8 -*-
"""Fase 226 — Cidade 05 | Conceito: função com return calculando diferença de variáveis externas."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_func_sub_ret = any(
        isinstance(no, ast.FunctionDef)
        and any(isinstance(s, ast.BinOp) and isinstance(s.op, ast.Sub) for s in ast.walk(no))
        and any(isinstance(r, ast.Return) for r in ast.walk(no))
        for no in ast.walk(arvore)
    )
    res = env.get("resultado")
    if tem_func_sub_ret and isinstance(res, (int, float)) and not isinstance(res, bool) and res >= 15:
        return None
    if not tem_func_sub_ret:
        return "Crie uma função com def que faça subtração (-) e devolva com return."
    return "Chame a função para que resultado seja >= 15."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 226,
    "titulo": "Função de Diferença na Cidade 05",
    "conceito_logica": "Função com def e return calculando subtração de valores",
    "boas_vindas_aria": "Na Fase 226 você define dois valores e cria uma função com subtração e return para calcular a diferença.",
    "missoes": [
        {
            "titulo": "Calcular diferença >= 15 com função e return",
            "objetivo": "Defina função com - e return (>= 15) e chame a função.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Diferença em função",
                    "paragrafos": [
                        "Encapsular uma subtração dentro de def permite reutilizar o cálculo de variação em vários pontos.",
                        "Ao chamar a função, o retorno fica disponível em resultado.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma função com def que use - e return (>= 15) e chame a função.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Função", "def deve conter - e return."],
                ["Resultado", "Chame a função para resultado >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Função de diferença executada! Energia atual: {energia}.",
            "dicas": [
                "Defina max_sinal = 45 e min_sinal = 25.",
                "Crie def diferenca_sinal(): return max_sinal - min_sinal e chame diferenca_sinal().",
                "45 - 25 devolve 20 (>= 15).",
            ],
        }
    ],
}