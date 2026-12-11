# -*- coding: utf-8 -*-
"""Fase 06: Coleta nos Coletores Solares — acumuladores e contadores."""
import ast


def _ini_6_1(ctx):
    return {"energia_base": ctx["energia"], "soma_setor": 0}


def _ver_6_1(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    if not tem_for:
        return "Use um laço for para somar valores em soma_setor."
    if "soma_setor" not in env or not isinstance(env["soma_setor"], (int, float)) or isinstance(env["soma_setor"], bool):
        return "Atualize soma_setor dentro do laço."
    if env["soma_setor"] <= ini["soma_setor"]:
        return "A variável soma_setor precisa aumentar durante o laço."
    if not saida.strip():
        return "Exiba o total acumulado com print(soma_setor)."
    return None


def _eng_6_1(env, ini, saida):
    return ini["energia_base"] + int(env["soma_setor"])


def _ini_6_2(ctx):
    return {"energia_base": ctx["energia"], "soma_setor": 0, "leituras": 0}


def _ver_6_2(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    if not tem_for:
        return "Use um laço for para atualizar soma_setor e leituras."
    if env.get("soma_setor", 0) <= 0 or env.get("leituras", 0) <= 0:
        return "Aumente tanto soma_setor quanto leituras dentro do laço."
    if not saida.strip():
        return "Exiba os resultados com print()."
    return None


def _eng_6_2(env, ini, saida):
    return ini["energia_base"] + int(env["soma_setor"]) + int(env["leituras"]) * 5


FASE = {
    "numero": 6,
    "titulo": "Coleta nos Coletores Solares",
    "boas_vindas_aria": "Os coletores solares recebem pequenos reforços a cada ciclo. Precisamos somar esses valores em um acumulador.",
    "missoes": [
        {
            "titulo": "Somar em um Acumulador",
            "objetivo": "Use um laço for para aumentar soma_setor e exiba com print(soma_setor).",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "Cada painel solar envia um pouco de energia por ciclo. Se não somarmos tudo em soma_setor, o total se perde.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "Um acumulador é uma variável que guarda um total que vai crescendo passo a passo.",
                        "soma_setor += 10 é um atalho para somar 10 ao valor que já está dentro de soma_setor.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Veja como somar pontos de 3 partidas em um placar:",
                    ],
                    "exemplo": "placar = 0\nfor jogo in range(3):\n    placar += 5\nprint(placar)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use um laço for para somar valores em soma_setor e mostre o resultado com print(soma_setor).",
                    ],
                },
            ],
            "inicial": _ini_6_1,
            "verificar": _ver_6_1,
            "energia_final": _eng_6_1,
            "sucesso": "Energia acumulada com sucesso! Energia: {energia}.",
            "dicas": [
                "Escreva um laço for e dentro dele aumente soma_setor (ex.: soma_setor += 10).",
                "Chame print(soma_setor) para ver o total.",
                "Confira se o nome da variável é soma_setor.",
            ],
        },
        {
            "titulo": "Acumulador e Contador Juntos",
            "objetivo": "No mesmo laço for, aumente soma_setor e leituras, e exiba com print().",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "Além de somar a energia em soma_setor, a ARIA quer saber quantas leituras (leituras) foram registradas.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "Contador conta quantas vezes algo ocorreu (geralmente somando 1); acumulador soma quantidades.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Contando caixas e somando itens em cada caixa:",
                    ],
                    "exemplo": "caixas = 0\nitens = 0\nfor i in range(2):\n    caixas += 1\n    itens += 4\nprint(caixas, itens)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use um laço for para aumentar soma_setor e leituras e exiba com print().",
                    ],
                },
            ],
            "inicial": _ini_6_2,
            "verificar": _ver_6_2,
            "energia_final": _eng_6_2,
            "sucesso": "Coleta e contagem registradas no setor! Energia: {energia}.",
            "dicas": [
                "Dentro do for, aumente soma_setor e também leituras (ex.: leituras += 1).",
                "Use print() para exibir os valores.",
                "Ambos começam em 0 antes do seu código.",
            ],
        },
    ],
}