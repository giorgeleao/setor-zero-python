# -*- coding: utf-8 -*-
"""Fase 63 — Comparar conjuntos com união (|) e interseção (&)."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "grupo_a": {"Norte", "Centro", "Sul"},
        "grupo_b": {"Centro", "Leste", "Oeste"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule a interseção (grupo_a & grupo_b) ou união (grupo_a | grupo_b) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "grupo_a": {"Norte", "Centro", "Sul"},
        "grupo_b": {"Centro", "Leste", "Oeste"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Compare grupo_a e grupo_b usando |, & ou - e exiba o resultado com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 63,
    "titulo": "Interseção de Redes",
    "conceito_logica": "Combinar e comparar conjuntos com & (interseção), | (união) e - (diferença)",
    "boas_vindas_aria": "Fase 63: conjuntos permitem achar o que é comum (&) ou juntar tudo (|) sem duplicar.",
    "missoes": [
        {
            "titulo": "Encontrar pontos em comum com &",
            "objetivo": "Use print(grupo_a & grupo_b) para ver os elementos presentes em ambos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador & entre dois conjuntos retorna a interseção: apenas os itens que aparecem nos dois."]},
                {"titulo": "História e contexto", "paragrafos": ["Compare grupo_a e grupo_b para descobrir quais regiões compartilham cobertura."]},
                {"titulo": "Exemplo neutro", "exemplo": 's1 = {1, 2, 3}\ns2 = {2, 3, 4}\nprint(s1 & s2)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba a interseção de grupo_a e grupo_b usando & e print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pontos em comum identificados! Energia atual: {energia}.",
            "dicas": ["Use o e-comercial (&) entre grupo_a e grupo_b dentro de print()."],
        },
        {
            "titulo": "Unir conjuntos com | ou diferença com -",
            "objetivo": "Use print(grupo_a | grupo_b) ou print(grupo_a - grupo_b) para analisar as redes.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Com | obtemos a união de todos os elementos únicos; com - obtemos os que estão no primeiro mas não no segundo."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique a união total ou a diferença exclusiva de grupo_a em relação a grupo_b."]},
                {"titulo": "Exemplo neutro", "exemplo": 's1 = {1, 2}\ns2 = {2, 3}\nprint(s1 | s2)\nprint(s1 - s2)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba o resultado de | ou - entre grupo_a e grupo_b com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Operação de conjuntos concluída! Energia atual: {energia}.",
            "dicas": ["Use | para união ou - para diferença dentro de print()."],
        },
    ],
}