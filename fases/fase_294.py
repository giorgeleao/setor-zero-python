# -*- coding: utf-8 -*-
"""Fase 294 — Detectar diferenças exclusivas de ambos os lados com ^."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "antes": {"N1", "N2", "N3"},
        "depois": {"N2", "N3", "N4"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(antes ^ depois) com print() para mostrar os itens exclusivos de cada lado."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "antes": {"N1", "N2", "N3"},
        "depois": {"N2", "N3", "N4"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(antes ^ depois) com print() para mostrar o total de alterações."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 294,
    "titulo": "Diferença Simétrica",
    "conceito_logica": "Identificar elementos exclusivos de cada conjunto usando ^",
    "boas_vindas_aria": "Fase 294: o operador ^ mantém o que mudou entre antes e depois, descartando o que ficou igual.",
    "missoes": [
        {
            "titulo": "Listar elementos exclusivos de antes ou depois com sorted(antes ^ depois)",
            "objetivo": "Use print(sorted(antes ^ depois)) para exibir os elementos alterados.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A diferença simétrica antes ^ depois retorna os itens que estão em apenas um dos conjuntos."]},
                {"titulo": "História e contexto", "paragrafos": ["Compare antes = {\"N1\", \"N2\", \"N3\"} e depois = {\"N2\", \"N3\", \"N4\"}."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"Y", "Z"}\nprint(sorted(a ^ b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(antes ^ depois) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Diferenças simétricas listadas! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(antes ^ depois))."],
        },
        {
            "titulo": "Contar o total de alterações com len(antes ^ depois)",
            "objetivo": "Use print(len(antes ^ depois)) para exibir a quantidade de diferenças.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len(antes ^ depois) mede quantos elementos entraram ou saíram entre os dois estados."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos itens diferem entre antes e depois."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"Y", "Z"}\nprint(len(a ^ b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(antes ^ depois) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total de alterações exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(antes ^ depois))."],
        },
    ],
}
