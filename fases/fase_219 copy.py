# -*- coding: utf-8 -*-
"""Fase 219 — Calcular interseção (&) e diferença (-) entre conjuntos."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "ativos": {"N1", "N2", "N3"},
        "seguros": {"N2", "N3", "N4"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba a interseção ativos & seguros usando print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "ativos": {"N1", "N2", "N3"},
        "seguros": {"N2", "N3", "N4"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba os itens que estão em ativos mas não em seguros (ativos - seguros) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 219,
    "titulo": "Interseção e Diferença",
    "conceito_logica": "Aplicar operações de conjunto (& para interseção e - para diferença)",
    "boas_vindas_aria": "Fase 219: & mostra o que aparece em ambos os conjuntos; - mostra o que sobra no primeiro.",
    "missoes": [
        {
            "titulo": "Exibir interseção entre ativos e seguros com ativos & seguros",
            "objetivo": "Use print(ativos & seguros) para mostrar os elementos comuns.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador & entre conjuntos retorna apenas os elementos presentes nos dois conjuntos ao mesmo tempo."]},
                {"titulo": "História e contexto", "paragrafos": ["Compare ativos = {\"N1\", \"N2\", \"N3\"} e seguros = {\"N2\", \"N3\", \"N4\"} para achar os comuns."]},
                {"titulo": "Exemplo neutro", "exemplo": 's1 = {"A", "B"}\ns2 = {"B", "C"}\nprint(s1 & s2)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba ativos & seguros usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Interseção de conjuntos exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(ativos & seguros)."],
        },
        {
            "titulo": "Exibir diferença ativos - seguros",
            "objetivo": "Use print(ativos - seguros) para mostrar o que está em ativos e não em seguros.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador - entre conjuntos remove do primeiro conjunto tudo que também pertence ao segundo."]},
                {"titulo": "História e contexto", "paragrafos": ["Identifique quais elementos de ativos não estão em seguros."]},
                {"titulo": "Exemplo neutro", "exemplo": 's1 = {"A", "B"}\ns2 = {"B", "C"}\nprint(s1 - s2)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba ativos - seguros usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Diferença de conjuntos exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(ativos - seguros)."],
        },
    ],
}
