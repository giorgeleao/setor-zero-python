# -*- coding: utf-8 -*-
"""Fase 277 — Cidade 06 | Conceito: função com return combinando potência (**) e multiplicação (*)."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_func_ret = any(
        isinstance(no, ast.FunctionDef)
        and any(isinstance(p, ast.BinOp) and isinstance(p.op, ast.Pow) for p in ast.walk(no))
        and any(isinstance(m, ast.BinOp) and isinstance(m.op, ast.Mult) for m in ast.walk(no))
        and any(isinstance(r, ast.Return) for r in ast.walk(no))
        for no in ast.walk(arvore)
    )
    res = env.get("resultado")
    if tem_func_ret and isinstance(res, (int, float)) and not isinstance(res, bool) and res >= 20:
        return None
    if not tem_func_ret:
        return "Crie uma função com def que combine ** e * e devolva com return."
    return "Chame a função para que resultado seja >= 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 277,
    "titulo": "Função com Potência e Multiplicação",
    "conceito_logica": "Função com def e return combinando exponenciação (**) e multiplicação (*)",
    "boas_vindas_aria": "Na Fase 277 você cria uma função que combina potência (**) e multiplicação (*) e devolve com return.",
    "missoes": [
        {
            "titulo": "Criar função com **, * e return >= 20",
            "objetivo": "Defina função com **, * e return (>= 20) e chame a função.",
            "secoes": [
                {
                    "titulo": "Novo conceito: ** e * dentro de def",
                    "paragrafos": [
                        "Encapsular uma potência multiplicada por um fator dentro de def organiza cálculos escalonados.",
                        "Chame a função para obter o retorno em resultado.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma função com def usando ** e *, retorne valor >= 20 e chame a função.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Função", "def deve conter **, * e return."],
                ["Resultado", "Chame a função para resultado >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Função com potência e multiplicação executada! Energia atual: {energia}.",
            "dicas": [
                "Escreva def amplificar_setor6(): return (3 ** 2) * 3.",
                "Fora da função, chame amplificar_setor6().",
                "9 * 3 devolve 27 (>= 20).",
            ],
        }
    ],
}