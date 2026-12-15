# -*- coding: utf-8 -*-
"""Fase 107 — Introduzir recursão com caso base claro."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "n": 4}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função recursiva com caso base (ex.: soma_ate(n) ou fatorial(n)) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "n": 5}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Chame sua função recursiva para n = 5 e exiba o resultado com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 107,
    "titulo": "Chamada em Espelho",
    "conceito_logica": "Resolver problemas dividindo-os em passos menores com recursão e caso base",
    "boas_vindas_aria": "Fase 107: uma função recursiva chama a si mesma para um problema menor até chegar no caso base.",
    "missoes": [
        {
            "titulo": "Criar função recursiva soma_ate(n)",
            "objetivo": "Defina soma_ate(n) com caso base if n <= 1: return n e passo n + soma_ate(n - 1); exiba soma_ate(n).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Toda função recursiva precisa de um caso base para parar e de uma chamada que reduza o problema."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma progressiva de 1 até n = 4 usando recursão."]},
                {"titulo": "Exemplo neutro", "exemplo": "def contar(x):\n    if x <= 1:\n        return 1\n    return 1 + contar(x - 1)\n\nprint(contar(3))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina soma_ate(n) recursiva, chame com n e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Recursão com caso base executada! Energia atual: {energia}.",
            "dicas": ["Comece a função com if n <= 1: return n."],
        },
        {
            "titulo": "Testar função recursiva para n = 5",
            "objetivo": "Defina e chame sua função recursiva com n = 5 e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Com o caso base bem definido, a mesma função resolve qualquer tamanho positivo de entrada."]},
                {"titulo": "História e contexto", "paragrafos": ["Agora n vale 5. Execute a função recursiva e confira a saída."]},
                {"titulo": "Exemplo neutro", "exemplo": "def soma_ate(k):\n    if k <= 1:\n        return k\n    return k + soma_ate(k - 1)\n\nprint(soma_ate(3))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Chame sua função recursiva com n = 5 e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Recursão validada para n = 5! Energia atual: {energia}.",
            "dicas": ["Chame print(soma_ate(n)) com n = 5."],
        },
    ],
}