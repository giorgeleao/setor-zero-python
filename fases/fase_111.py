# -*- coding: utf-8 -*-
"""Fase 111 — Desempacotar tuplas diretamente no cabeçalho de laços for."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "pares": [("N1", 40), ("N2", 65), ("N3", 30)],
    }


def _ver_m1(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 3:
        return "Use for nome, carga in pares: e exiba nome e carga com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "pares": [("N1", 40), ("N2", 65), ("N3", 30)],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Some as cargas usando desempacotamento (sum(carga for _, carga in pares)) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 111,
    "titulo": "Pares na Malha",
    "conceito_logica": "Desempacotar tuplas em laços for nome, valor in seq:",
    "boas_vindas_aria": "Fase 111: desempacotar tuplas direto no for deixa o laço mais limpo e legível.",
    "missoes": [
        {
            "titulo": "Percorrer pares (nome, carga) no laço for",
            "objetivo": "Use for nome, carga in pares: e exiba nome e carga com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Quando cada item da lista é uma tupla de dois valores, for a, b in lista: já separa os dois em variáveis."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista pares tem tuplas com identificador e carga: [(\"N1\", 40), (\"N2\", 65), (\"N3\", 30)]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'coords = [("X", 10), ("Y", 20)]\nfor eixo, val in coords:\n    print(eixo, val)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Desempacote nome, carga in pares no for e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pares percorridos com clareza! Energia atual: {energia}.",
            "dicas": ["Use for nome, carga in pares: e chame print(nome, carga)."],
        },
        {
            "titulo": "Somar cargas ignorando o nome com _",
            "objetivo": "Use print(sum(carga for _, carga in pares)) para somar apenas o segundo valor de cada tupla.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar _ como nome de variável indica que aquele valor da tupla não será usado no cálculo."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma de todas as cargas em pares."]},
                {"titulo": "Exemplo neutro", "exemplo": 'coords = [("X", 10), ("Y", 20)]\nprint(sum(v for _, v in coords))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Some a segunda posição de cada tupla em pares e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma por desempacotamento concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(carga for _, carga in pares))."],
        },
    ],
}