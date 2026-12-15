# -*- coding: utf-8 -*-
"""Fase 78 — Identificar itens faltantes ou novos comparando coleções."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "esperados": {"N1", "N2", "N3", "N4"},
        "ativos": {"N1", "N3"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule os nós faltantes com esperados - ativos e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "esperados": {"N1", "N2", "N3", "N4"},
        "ativos": {"N1", "N3"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba a quantidade de nós faltantes com len(esperados - ativos) usando print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 78,
    "titulo": "Radar de Ausências",
    "conceito_logica": "Descobrir o que falta ou sobra entre dois conjuntos usando - e len()",
    "boas_vindas_aria": "Fase 78: subtrair conjuntos (A - B) mostra exatamente o que está em A mas não em B.",
    "missoes": [
        {
            "titulo": "Listar nós esperados que estão inativos",
            "objetivo": "Use print(esperados - ativos) para mostrar quais nós esperados não estão ativos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em conjuntos (set), A - B retorna os elementos que pertencem a A mas não pertencem a B."]},
                {"titulo": "História e contexto", "paragrafos": ["Temos esperados = {\"N1\", \"N2\", \"N3\", \"N4\"} e ativos = {\"N1\", \"N3\"}."]},
                {"titulo": "Exemplo neutro", "exemplo": 'meta = {1, 2, 3}\nfeitos = {1}\nprint(meta - feitos)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba esperados - ativos usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Nós ausentes detectados! Energia atual: {energia}.",
            "dicas": ["Use o sinal de subtração (-) entre esperados e ativos dentro de print()."],
        },
        {
            "titulo": "Contar quantos nós estão faltando",
            "objetivo": "Use print(len(esperados - ativos)) para mostrar o total de ausências.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre a diferença de dois conjuntos informa quantos itens estão faltando."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos nós de esperados não aparecem em ativos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'meta = {1, 2, 3}\nfeitos = {1}\nprint(len(meta - feitos))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(esperados - ativos) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total de ausências exibido! Energia atual: {energia}.",
            "dicas": ["Envolva esperados - ativos com len(...) dentro de print()."],
        },
    ],
}