# -*- coding: utf-8 -*-
"""Fase 297 — Cidade 06 | Conceito: função com return combinando potência (**) e subtração (-)."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_func_ret = any(
        isinstance(no, ast.FunctionDef)
        and any(isinstance(p, ast.BinOp) and isinstance(p.op, ast.Pow) for p in ast.walk(no))
        and any(isinstance(s, ast.BinOp) and isinstance(s.op, ast.Sub) for s in ast.walk(no))
        and any(isinstance(r, ast.Return) for r in ast.walk(no))
        for no in ast.walk(arvore)
    )
    res = env.get("resultado")
    if tem_func_ret and isinstance(res, (int, float)) and not isinstance(res, bool) and res >= 20:
        return None
    if not tem_func_ret:
        return "Crie uma função com def que combine ** e - e devolva com return."
    return "Chame a função para que resultado seja >= 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 297,
    "titulo": "Função com Potência e Subtração",
    "conceito_logica": "Função com def e return combinando exponenciação (**) e subtração (-)",
    "boas_vindas_aria": "Na Fase 297 você cria uma função que combina potência (**) e subtração (-) e devolve com return.",
    "missoes": [
        {
            "titulo": "Criar função com **, - e return >= 20",
            "objetivo": "Defina função com **, - e return (>= 20) e chame a função.",
            "secoes": [
                {
                    "titulo": "Novo conceito: ** e - dentro de def",
                    "paragrafos": [
                        "Encapsular uma potência subtraída por um ajuste dentro de def ajuda a calcular margens escalonadas.",
                        "Chame a função para obter o retorno em resultado.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma função com def usando ** e -, retorne valor >= 20 e chame a função.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Função", "def deve conter **, - e return."],
                ["Resultado", "Chame a função para resultado >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Função com potência e subtração executada! Energia atual: {energia}.",
            "dicas": [
                "Escreva def ajuste_potencia6(): return (5 ** 2) - 3.",
                "Fora da função, chame ajuste_potencia6().",
                "25 - 3 devolve 22 (>= 20).",
            ],
        }
    ],
}