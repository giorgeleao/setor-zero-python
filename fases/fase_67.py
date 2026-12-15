# -*- coding: utf-8 -*-
"""Fase 67 — Calcular médias com segurança quando a lista pode estar vazia."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "amostras": [50, 70, 90]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule a média de amostras usando sum(amostras) / len(amostras) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "amostras": []}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Proteja contra lista vazia com if amostras: ... else: ... e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 67,
    "titulo": "Média Segura",
    "conceito_logica": "Evitar divisão por zero em listas vazias com if colecao:",
    "boas_vindas_aria": "Fase 67: dividir por len(lista) exige cuidado quando a lista chega vazia.",
    "missoes": [
        {
            "titulo": "Calcular média de amostras preenchidas",
            "objetivo": "Use print(sum(amostras) / len(amostras)) para calcular a média.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A média aritmética é a soma dos elementos (sum) dividida pela quantidade de elementos (len)."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista amostras tem [50, 70, 90]. Calcule sua média."]},
                {"titulo": "Exemplo neutro", "exemplo": "notas = [8, 10]\nprint(sum(notas) / len(notas))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Calcule e exiba a média de amostras usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Média calculada! Energia atual: {energia}.",
            "dicas": ["Use sum(amostras) / len(amostras) dentro de print()."],
        },
        {
            "titulo": "Tratar lista vazia sem erro",
            "objetivo": "Use if amostras: para calcular a média e else: para exibir mensagem quando estiver vazia.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em Python, uma lista vazia ([]) vale False em um if; testar if lista: evita ZeroDivisionError."]},
                {"titulo": "História e contexto", "paragrafos": ["Agora amostras chegou vazia ([]). Evite divisão por zero com if / else."]},
                {"titulo": "Exemplo neutro", "exemplo": 'dados = []\nif dados:\n    print(sum(dados) / len(dados))\nelse:\n    print("Sem dados")'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use if amostras: / else: e exiba a saída com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lista vazia tratada com segurança! Energia atual: {energia}.",
            "dicas": ["Teste if amostras: antes de dividir por len(amostras)."],
        },
    ],
}