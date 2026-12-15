# -*- coding: utf-8 -*-
"""Fase 57 — Construir dicionários em uma linha com dict comprehension."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "canais": ["C1", "C2", "C3"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie um dicionário com {c: 100 for c in canais} (ou similar) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "numeros": [2, 3, 4]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie um dicionário mapeando cada número ao seu quadrado {n: n ** 2 for n in numeros} e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 57,
    "titulo": "Mapa Instantâneo",
    "conceito_logica": "Criar dicionários de forma concisa com dict comprehension",
    "boas_vindas_aria": "Fase 57: assim como listas, dicionários também podem ser gerados em uma única expressão.",
    "missoes": [
        {
            "titulo": "Inicializar canais com carga padrão",
            "objetivo": "Use {c: 100 for c in canais} e exiba o dicionário com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A sintaxe {chave: valor for item in sequencia} cria um dicionário percorrendo uma sequência."]},
                {"titulo": "História e contexto", "paragrafos": ["Crie um mapa inicial para canais = [\"C1\", \"C2\", \"C3\"] com carga 100 em cada."]},
                {"titulo": "Exemplo neutro", "exemplo": 'nomes = ["A", "B"]\nd = {n: 0 for n in nomes}\nprint(d)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Gere o dicionário para canais com dict comprehension e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapa de canais criado! Energia atual: {energia}.",
            "dicas": ["Use chaves {} com {c: 100 for c in canais}."],
        },
        {
            "titulo": "Mapear números ao quadrado",
            "objetivo": "Use {n: n ** 2 for n in numeros} e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O valor de cada entrada em dict comprehension pode ser o resultado de qualquer cálculo com o item."]},
                {"titulo": "História e contexto", "paragrafos": ["Para numeros = [2, 3, 4], gere um dicionário ligando cada número ao seu quadrado."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [1, 2]\nprint({x: x * 3 for x in xs})"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Crie o dicionário com {n: n ** 2 for n in numeros} e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Tabela de quadrados gerada! Energia atual: {energia}.",
            "dicas": ["Use ** para potência (n ** 2) dentro do dict comprehension."],
        },
    ],
}