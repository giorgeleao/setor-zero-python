# -*- coding: utf-8 -*-
"""Fase 89 — Cidade 02: Malha Conectada | Conceito: função com decisão interna e return."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_func_if_ret = any(
        isinstance(no, ast.FunctionDef)
        and any(isinstance(sub, ast.If) for sub in ast.walk(no))
        and any(isinstance(sub, ast.Return) for sub in ast.walk(no))
        for no in ast.walk(arvore)
    )
    res = env.get("resultado")
    if tem_func_if_ret and res is not None:
        return None
    if not tem_func_if_ret:
        return "Crie uma função com def que tenha um if e um return dentro dela."
    return "Chame a função para que o valor de return seja armazenado em resultado."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 89,
    "titulo": "Função com Decisão e Retorno",
    "conceito_logica": "Encapsular decisão (if) e retorno (return) dentro de def",
    "boas_vindas_aria": "Na Fase 89 você coloca uma decisão if dentro de uma função def e devolve o resultado com return.",
    "missoes": [
        {
            "titulo": "Criar função com if e return",
            "objetivo": "Defina uma função com if e return e chame-a no código.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Lógica dentro de função",
                    "paragrafos": [
                        "Colocar if e return dentro de def deixa a regra isolada e fácil de testar.",
                        "Ao chamar a função, o valor retornado fica disponível em resultado.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Escreva uma função com def contendo if e return, e chame a função.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Função", "def deve conter if e return."],
                ["Execução", "Chame a função para gerar resultado."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Função com decisão e retorno executada! Energia atual: {energia}.",
            "dicas": [
                "Crie def avaliar(): com nivel = 10 dentro.",
                "Use if nivel >= 5: return 'ok' e chame avaliar().",
                "Confira a indentação do if e do return.",
            ],
        }
    ],
}