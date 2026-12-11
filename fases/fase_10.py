# -*- coding: utf-8 -*-
"""Fase 10: Horizonte da Metrópole — combinar repetição, condição e estado."""
import ast


def _ini_10_1(ctx):
    return {"energia_base": ctx["energia"], "setores_ativos": 0, "meta_setores": 3}


def _ver_10_1(arvore, saida, env, ini):
    tem_loop = any(isinstance(no, (ast.For, ast.While)) for no in ast.walk(arvore))
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    if not tem_loop:
        return "Use um laço (for ou while) para ativar os setores."
    if not tem_if:
        return "Inclua um if na lógica para verificar o estado dos setores."
    if env.get("setores_ativos", 0) < ini["meta_setores"]:
        return f"Leve setores_ativos até pelo menos {ini['meta_setores']}."
    if not saida.strip():
        return "Exiba o progresso com print()."
    return None


def _eng_10_1(env, ini, saida):
    return ini["energia_base"] + int(env.get("setores_ativos", 3)) * 12


def _ini_10_2(ctx):
    return {"energia_base": ctx["energia"], "setores_ativos": 3, "meta_setores": 5}


def _ver_10_2(arvore, saida, env, ini):
    tem_loop = any(isinstance(no, (ast.For, ast.While)) for no in ast.walk(arvore))
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    if not tem_loop or not tem_if:
        return "Combine um laço (for ou while) e uma condição if."
    if env.get("setores_ativos", 0) < ini["meta_setores"]:
        return f"Eleve setores_ativos até pelo menos {ini['meta_setores']} para concluir o horizonte."
    if not saida.strip():
        return "Exiba uma mensagem final com print()."
    return None


def _eng_10_2(env, ini, saida):
    return ini["energia_base"] + int(env.get("setores_ativos", 5)) * 15


FASE = {
    "numero": 10,
    "titulo": "Horizonte da Metrópole",
    "boas_vindas_aria": "Os primeiros bairros já respondem. Vamos juntar repetição e decisão para abrir o horizonte da metrópole!",
    "missoes": [
        {
            "titulo": "Ativar os Primeiros Setores",
            "objetivo": "Use um laço (for/while) e um if para levar setores_ativos até >= 3 e exiba com print().",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "O horizonte da cidade começa a ganhar forma, mas os novos blocos precisam ser ativados com critério.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "Resolver problemas maiores envolve juntar peças simples: repetir uma ação e testar condições ao longo do caminho.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Organizando caixas em prateleiras e avisando quando passar de 1:",
                    ],
                    "exemplo": 'caixas = 0\nfor i in range(3):\n    caixas += 1\n    if caixas >= 2:\n        print("Prateleira avançando:", caixas)',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Combine um laço e um if para deixar setores_ativos >= 3 e mostre com print().",
                    ],
                },
            ],
            "inicial": _ini_10_1,
            "verificar": _ver_10_1,
            "energia_final": _eng_10_1,
            "sucesso": "Primeiros setores do horizonte ativados! Energia: {energia}.",
            "dicas": [
                "Use for ou while para somar em setores_ativos.",
                "Inclua um if dentro do código.",
                "Exiba uma mensagem com print().",
            ],
        },
        {
            "titulo": "Expandir Até a Meta Final",
            "objetivo": "Partindo de setores_ativos = 3, use laço e if para chegar a >= 5 e exiba com print().",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "Com 3 setores ativos, o horizonte já brilha, mas a meta desta etapa é chegar a 5 setores conectados.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "Cada nova missão parte do estado atual e exige ajustar a lógica sem perder a clareza.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Completando pontos até atingir um alvo:",
                    ],
                    "exemplo": "alvo = 5\nwhile alvo < 6:\n    alvo += 1\nprint(alvo)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use laço e if para elevar setores_ativos até >= 5 e exiba com print().",
                    ],
                },
            ],
            "inicial": _ini_10_2,
            "verificar": _ver_10_2,
            "energia_final": _eng_10_2,
            "sucesso": "Horizonte da metrópole conectado com 5+ setores! Energia: {energia}.",
            "dicas": [
                "setores_ativos já começa em 3; some mais pelo menos 2.",
                "Mantenha um laço (for ou while) e um if no código.",
                "Finalize exibindo com print().",
            ],
        },
    ],
}