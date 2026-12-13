# -*- coding: utf-8 -*-
"""Fase 208 — Cidade 05 | Conceito: função com return usando potência (**)."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_func_pow_ret = any(
        isinstance(no, ast.FunctionDef)
        and any(isinstance(p, ast.BinOp) and isinstance(p.op, ast.Pow) for p in ast.walk(no))
        and any(isinstance(r, ast.Return) for r in ast.walk(no))
        for no in ast.walk(arvore)
    )
    res = env.get("resultado")
    if tem_func_pow_ret and isinstance(res, (int, float)) and not isinstance(res, bool) and res >= 16:
        return None
    if not tem_func_pow_ret:
        return "Crie uma função com def que use potência (**) e devolva com return."
    return "Chame a função para que resultado seja >= 16."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 208,
    "titulo": "Função de Potência com return",
    "conceito_logica": "Encapsular exponenciação (**) e retorno em função def",
    "boas_vindas_aria": "Na Fase 208 você cria uma função que calcula uma potência com ** e devolve com return.",
    "missoes": [
        {
            "titulo": "Criar função com ** e return >= 16",
            "objetivo": "Defina função com ** e return (>= 16) e chame a função.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Potência em função",
                    "paragrafos": [
                        "Encapsular uma exponenciação dentro de def deixa o cálculo organizado e reutilizável.",
                        "Ao chamar a função, o retorno fica disponível em resultado.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma função com def que use ** e return (>= 16) e chame a função.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Função", "def deve conter ** e return."],
                ["Resultado", "Chame a função para resultado >= 16."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Função de potência executada! Energia atual: {energia}.",
            "dicas": [
                "Escreva def elevar_pulso(): return 4 ** 2.",
                "Fora da função, chame elevar_pulso().",
                "4 ** 2 devolve 16 (>= 16).",
            ],
        }
    ],
}