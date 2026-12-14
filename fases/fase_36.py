# -*- coding: utf-8 -*-
"""Fase 36 — Parear duas listas em paralelo com zip()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "nomes": ["Gerador 1", "Gerador 2"],
        "cargas": [75, 90],
    }


def _ver_m1(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 2:
        return "Percorra zip(nomes, cargas) com for e exiba cada par com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "nomes": ["Gerador 1", "Gerador 2"],
        "cargas": [75, 90],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie um dicionário com dict(zip(nomes, cargas)) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 36,
    "titulo": "Pareamento de Dados",
    "conceito_logica": "Percorrer duas listas juntas com zip() e montar dicionários",
    "boas_vindas_aria": "Fase 36: zip() une duas listas posição por posição como um zíper.",
    "missoes": [
        {
            "titulo": "Exibir pares com zip(nomes, cargas)",
            "objetivo": "Use for nome, carga in zip(nomes, cargas): e imprima cada par com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função zip(lista1, lista2) combina elementos de duas listas ao mesmo tempo em um laço for."]},
                {"titulo": "História e contexto", "paragrafos": ["Temos nomes = [\"Gerador 1\", \"Gerador 2\"] e cargas = [75, 90]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = ["P1", "P2"]\nb = [10, 20]\nfor x, y in zip(a, b):\n    print(x, y)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Percorra zip(nomes, cargas) e exiba nome e carga com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Listas pareadas com sucesso! Energia atual: {energia}.",
            "dicas": ["Use for n, c in zip(nomes, cargas): e print(n, c)."],
        },
        {
            "titulo": "Transformar pares em dicionário com dict(zip())",
            "objetivo": "Use print(dict(zip(nomes, cargas))) para criar um dicionário a partir das duas listas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar zip(chaves, valores) dentro de dict() cria um dicionário completo em uma única expressão."]},
                {"titulo": "História e contexto", "paragrafos": ["Converta nomes e cargas em um dicionário para consulta rápida."]},
                {"titulo": "Exemplo neutro", "exemplo": 'k = ["x", "y"]\nv = [1, 2]\nprint(dict(zip(k, v)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Crie e exiba o dicionário com print(dict(zip(nomes, cargas)))."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Dicionário gerado via zip! Energia atual: {energia}.",
            "dicas": ["Escreva print(dict(zip(nomes, cargas)))."],
        },
    ],
}