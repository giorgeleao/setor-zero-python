# -*- coding: utf-8 -*-
"""Fase 128 — Cidade 03: Núcleo Violeta | Conceito: função com return calculando diferença."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_func_sub_ret = any(
        isinstance(no, ast.FunctionDef)
        and any(isinstance(b, ast.BinOp) and isinstance(b.op, ast.Sub) for b in ast.walk(no))
        and any(isinstance(r, ast.Return) for r in ast.walk(no))
        for no in ast.walk(arvore)
    )
    res = env.get("resultado")
    if tem_func_sub_ret and isinstance(res, (int, float)) and not isinstance(res, bool) and res >= 10:
        return None
    if not tem_func_sub_ret:
        return "Crie uma função com def que faça subtração (-) e devolva o resultado com return."
    return "Chame a função para que resultado seja >= 10."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 128,
    "titulo": "Função de Diferença com return",
    "conceito_logica": "Encapsular subtração e retorno dentro de função def",
    "boas_vindas_aria": "Na Fase 128 você cria uma função que calcula uma diferença e devolve o valor com return.",
    "missoes": [
        {
            "titulo": "Criar função com subtração e return >= 10",
            "objetivo": "Defina função com - e return (>= 10) e chame a função.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Cálculo isolado em função",
                    "paragrafos": [
                        "Isolar fórmulas em funções evita repetir contas em vários pontos do código.",
                        "Ao chamar a função, o retorno fica disponível em resultado.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma função com def que use - e return (>= 10) e chame a função.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Função", "def deve conter - e return."],
                ["Resultado", "Chame a função para resultado >= 10."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Função de diferença executada! Energia atual: {energia}.",
            "dicas": [
                "Escreva def diferenca_rede(): return 30 - 12.",
                "Fora da função, chame diferenca_rede().",
                "30 - 12 devolve 18 (>= 10).",
            ],
        }
    ],
}