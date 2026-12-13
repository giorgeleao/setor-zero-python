# -*- coding: utf-8 -*-
"""Fase 92 — Cidade 02: Malha Conectada | Conceito: troca de valores com variável auxiliar."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    atribuicoes = [
        no.targets[0].id
        for no in ast.walk(arvore)
        if isinstance(no, ast.Assign) and len(no.targets) == 1 and isinstance(no.targets[0], ast.Name)
    ]
    tem_aux = len(set(atribuicoes)) >= 3
    a = env.get("canal_a")
    b = env.get("canal_b")
    if tem_aux and a is not None and b is not None and a != b:
        return None
    if not tem_aux:
        return "Use uma variável auxiliar para guardar um valor temporário antes de trocar canal_a e canal_b."
    return "Defina canal_a e canal_b com valores diferentes e faça a troca entre eles."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 92,
    "titulo": "Troca de Canais com Auxiliar",
    "conceito_logica": "Troca de valores entre variáveis usando variável temporária",
    "boas_vindas_aria": "Na Fase 92 você troca os valores de dois canais sem perder nenhum dado usando uma variável auxiliar.",
    "missoes": [
        {
            "titulo": "Trocar canal_a e canal_b com auxiliar",
            "objetivo": "Crie canal_a e canal_b (valores distintos) e troque os valores usando uma variável auxiliar.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Variável auxiliar",
                    "paragrafos": [
                        "Se você fizer canal_a = canal_b direto, o valor antigo de canal_a será sobrescrito e perdido.",
                        "Guardar o valor inicial em uma variável auxiliar (ex.: aux) preserva o dado para a troca.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina canal_a e canal_b com valores diferentes, use uma variável auxiliar e conclua a troca.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Troca segura", "Use pelo menos 3 nomes de variáveis distintas na troca."],
                ["Valores", "canal_a e canal_b devem existir e ser diferentes."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Canais trocados sem perda de dados! Energia atual: {energia}.",
            "dicas": [
                "Comece com canal_a = 10 e canal_b = 20.",
                "Guarde aux = canal_a, depois faça canal_a = canal_b.",
                "Por fim, faça canal_b = aux.",
            ],
        }
    ],
}