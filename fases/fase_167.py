# -*- coding: utf-8 -*-
"""Fase 167 — Cidade 05 | Conceito: função com return e decisão if interna."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_func_if_ret = any(
        isinstance(no, ast.FunctionDef)
        and any(isinstance(i, ast.If) for i in ast.walk(no))
        and any(isinstance(r, ast.Return) for r in ast.walk(no))
        for no in ast.walk(arvore)
    )
    res = env.get("resultado")
    if tem_func_if_ret and isinstance(res, (int, float)) and not isinstance(res, bool) and res >= 15:
        return None
    if not tem_func_if_ret:
        return "Crie uma função com def que tenha if e return dentro dela."
    return "Chame a função para que resultado seja >= 15."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 167,
    "titulo": "Função com Decisão Interna",
    "conceito_logica": "Decisão if dentro de função def com retorno numérico",
    "boas_vindas_aria": "Na Fase 167 você coloca um if dentro de uma função e devolve o valor calculado com return.",
    "missoes": [
        {
            "titulo": "Criar função com if e return >= 15",
            "objetivo": "Defina função com if e return (>= 15) e chame a função.",
            "secoes": [
                {
                    "titulo": "Novo conceito: if dentro de def",
                    "paragrafos": [
                        "Dentro de uma função, você pode usar if para escolher qual valor retornar conforme a situação.",
                        "Ao chamar a função, o retorno fica disponível em resultado.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma função com def contendo if e return (>= 15) e chame a função.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Função", "def deve conter if e return."],
                ["Resultado", "Chame a função para resultado >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Função com decisão interna executada! Energia atual: {energia}.",
            "dicas": [
                "Escreva def ajustar_carga(): carga = 25; if carga >= 20: return carga.",
                "Fora da função, chame ajustar_carga().",
                "O retorno 25 atende à meta >= 15.",
            ],
        }
    ],
}