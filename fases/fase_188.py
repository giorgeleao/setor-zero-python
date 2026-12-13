# -*- coding: utf-8 -*-
"""Fase 188 — Cidade 06 | Conceito: função com return usando variável externa."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_func_ret = any(
        isinstance(no, ast.FunctionDef) and any(isinstance(sub, ast.Return) for sub in ast.walk(no))
        for no in ast.walk(arvore)
    )
    res = env.get("resultado")
    if tem_func_ret and isinstance(res, (int, float)) and not isinstance(res, bool) and res >= 20:
        return None
    if not tem_func_ret:
        return "Crie uma função com def e return e chame a função após definir a variável."
    return "Chame a função para que resultado seja >= 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 188,
    "titulo": "Função com Parâmetro de Contexto",
    "conceito_logica": "Função com def e return operando sobre variável definida no programa",
    "boas_vindas_aria": "Na Fase 188 você define um fator antes e usa uma função com return para calcular o resultado.",
    "missoes": [
        {
            "titulo": "Calcular retorno >= 20 com função",
            "objetivo": "Crie uma variável, defina função com return e chame a função para resultado >= 20.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Função e variáveis externas",
                    "paragrafos": [
                        "Quando a função é chamada após a criação de uma variável, ela consegue ler esse valor durante a execução.",
                        "O valor devolvido pelo return fica disponível em resultado.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina uma variável numérica, crie função com return (>= 20) e chame a função.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Função", "Use def e return."],
                ["Resultado", "Chame a função para resultado >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Função com contexto executada! Energia atual: {energia}.",
            "dicas": [
                "Defina fator = 7 antes da função.",
                "Crie def calcular_pulso(): return fator * 4 e chame calcular_pulso().",
                "7 * 4 devolve 28 (>= 20).",
            ],
        }
    ],
}