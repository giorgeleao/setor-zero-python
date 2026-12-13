# -*- coding: utf-8 -*-
"""Fase 98 — Cidade 02: Malha Conectada | Conceito: função com variáveis locais e return."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_func_ret = any(
        isinstance(no, ast.FunctionDef)
        and any(isinstance(sub, ast.Assign) for sub in ast.walk(no))
        and any(isinstance(sub, ast.Return) for sub in ast.walk(no))
        for no in ast.walk(arvore)
    )
    res = env.get("resultado")
    if tem_func_ret and isinstance(res, (int, float)) and not isinstance(res, bool) and res >= 20:
        return None
    if not tem_func_ret:
        return "Crie uma função com def que calcule uma variável interna e devolva o valor com return."
    return "Chame a função para que resultado seja >= 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 98,
    "titulo": "Cálculo Interno em Função",
    "conceito_logica": "Organização de variáveis internas dentro de def com return",
    "boas_vindas_aria": "Na Fase 98 você organiza cálculos intermediários dentro de uma função e devolve o resultado final com return.",
    "missoes": [
        {
            "titulo": "Criar função com cálculo interno e return",
            "objetivo": "Defina função com atribuição interna e return (>= 20) e chame a função.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Cálculos dentro de def",
                    "paragrafos": [
                        "Uma função pode criar variáveis internas para organizar etapas antes de devolver a resposta com return.",
                        "Isso mantém o código limpo e fácil de reaproveitar.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Escreva uma função com def, faça um cálculo dentro dela, retorne um valor >= 20 e chame a função.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Função", "def deve ter atribuição e return."],
                ["Resultado", "Chame a função para obter resultado >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Função com cálculo interno executada! Energia atual: {energia}.",
            "dicas": [
                "Dentro de def calcular_setor():, crie base = 15 e extra = 10.",
                "Escreva return base + extra e, fora da função, chame calcular_setor().",
                "15 + 10 devolve 25 (>= 20).",
            ],
        }
    ],
}