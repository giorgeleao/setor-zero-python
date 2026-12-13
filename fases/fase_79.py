# -*- coding: utf-8 -*-
"""Fase 79 — Cidade 02: Malha Conectada | Conceito: reutilizar função com return e combinar resultado."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_func_return = any(
        isinstance(no, ast.FunctionDef) and any(isinstance(sub, ast.Return) for sub in ast.walk(no))
        for no in ast.walk(arvore)
    )
    bonus = env.get("bonus_malha")
    res = env.get("resultado")
    if (
        tem_func_return
        and isinstance(res, (int, float))
        and not isinstance(res, bool)
        and isinstance(bonus, (int, float))
        and not isinstance(bonus, bool)
        and bonus >= res
        and bonus >= 15
    ):
        return None
    if not tem_func_return:
        return "Crie uma função com def e return que devolva um número."
    return "Chame a função e use o valor retornado (resultado) para compor bonus_malha (>= 15)."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 79,
    "titulo": "Composição com return",
    "conceito_logica": "Usar o retorno de uma função para compor outro cálculo",
    "boas_vindas_aria": "Na Fase 79 você pega o valor devolvido por uma função e usa esse resultado em uma nova conta.",
    "missoes": [
        {
            "titulo": "Compor bonus_malha a partir do return",
            "objetivo": "Defina função com return, chame-a e calcule bonus_malha >= 15.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Compor com retorno",
                    "paragrafos": [
                        "Quando uma função usa return, o valor devolvido fica disponível em resultado após a chamada.",
                        "Você pode somar, multiplicar ou usar esse valor em outras variáveis.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie def base_rede(): com return, chame base_rede() e defina bonus_malha >= 15.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Função", "Use def, return e chame a função."],
                ["Variável", "bonus_malha deve ser >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Composição de função concluída! Energia atual: {energia}.",
            "dicas": [
                "Escreva def base_rede(): return 15.",
                "Chame base_rede() na linha seguinte.",
                "Depois, defina bonus_malha = resultado + 5 (ou outro valor >= 15).",
            ],
        }
    ],
}