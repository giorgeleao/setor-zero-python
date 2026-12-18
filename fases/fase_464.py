# -*- coding: utf-8 -*-
"""Fase 464 — Verificar cobertura de conjuntos com issubset()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "nucleo": {"N1", "N2"},
        "rede": {"N1", "N2", "N3", "N4"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba nucleo.issubset(rede) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "nucleo": {"N1", "N2"},
        "rede": {"N1", "N2", "N3", "N4"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba rede.issuperset(nucleo) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 464,
    "titulo": "Cobertura de Rede",
    "conceito_logica": "Confirmar subconjuntos e superconjuntos com .issubset() e .issuperset()",
    "boas_vindas_aria": "Fase 464: verificar cobertura garante que todo o núcleo está contido na rede.",
    "missoes": [
        {
            "titulo": "Confirmar se nucleo é subconjunto de rede",
            "objetivo": "Use print(nucleo.issubset(rede)) para exibir True.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .issubset() retorna True quando todos os elementos de nucleo estão em rede."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se nucleo está inteiramente contido em rede."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X"}\nb = {"X", "Y"}\nprint(a.issubset(b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba nucleo.issubset(rede) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Subconjunto confirmado! Energia atual: {energia}.",
            "dicas": ["Escreva print(nucleo.issubset(rede))."],
        },
        {
            "titulo": "Confirmar se rede é superconjunto de nucleo",
            "objetivo": "Use print(rede.issuperset(nucleo)) para exibir True.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .issuperset() é a leitura inversa: confirma se rede cobre nucleo."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se rede contém todos os itens de nucleo."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X"}\nb = {"X", "Y"}\nprint(b.issuperset(a))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba rede.issuperset(nucleo) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Superconjunto confirmado! Energia atual: {energia}.",
            "dicas": ["Escreva print(rede.issuperset(nucleo))."],
        },
    ],
}
