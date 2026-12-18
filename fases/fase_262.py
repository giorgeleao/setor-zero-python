# -*- coding: utf-8 -*-
"""Fase 262 — Somar campos internos de dicionários filtrados."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "equipes": [
            {"nome": "Alfa", "metricas": {"pts": 40, "bonus": 10}, "ativa": True},
            {"nome": "Beta", "metricas": {"pts": 60, "bonus": 5}, "ativa": False},
            {"nome": "Gama", "metricas": {"pts": 50, "bonus": 15}, "ativa": True},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Some e['metricas']['pts'] para equipes com ativa == True e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "equipes": [
            {"nome": "Alfa", "metricas": {"pts": 40, "bonus": 10}, "ativa": True},
            {"nome": "Beta", "metricas": {"pts": 60, "bonus": 5}, "ativa": False},
            {"nome": "Gama", "metricas": {"pts": 50, "bonus": 15}, "ativa": True},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Some pts + bonus das equipes ativas e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 262,
    "titulo": "Mapas Aninhados",
    "conceito_logica": "Acessar e somar campos dentro de dicionários aninhados sob filtro",
    "boas_vindas_aria": "Fase 262: encadear ['metricas']['pts'] lê o indicador interno de cada equipe ativa.",
    "missoes": [
        {
            "titulo": "Somar metricas['pts'] das equipes ativas",
            "objetivo": "Use print(sum(e[\"metricas\"][\"pts\"] for e in equipes if e[\"ativa\"])) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão e[\"metricas\"][\"pts\"] navega dois níveis de dicionário para somar apenas equipes ativas."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma de pts das equipes com ativa == True."]},
                {"titulo": "Exemplo neutro", "exemplo": 'gs = [{"v": {"x": 10}, "ok": True}, {"v": {"x": 5}, "ok": False}]\nprint(sum(g["v"]["x"] for g in gs if g["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(e[\"metricas\"][\"pts\"] for e in equipes if e[\"ativa\"]) com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pontos aninhados das equipes ativas somados! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(e[\"metricas\"][\"pts\"] for e in equipes if e[\"ativa\"]))."],
        },
        {
            "titulo": "Somar pts + bonus das equipes ativas",
            "objetivo": "Use print(sum(e[\"metricas\"][\"pts\"] + e[\"metricas\"][\"bonus\"] for e in equipes if e[\"ativa\"])) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar pts + bonus dentro da expressão geradora consolida o score completo de cada equipe ativa."]},
                {"titulo": "História e contexto", "paragrafos": ["Some pts e bonus das equipes ativas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'gs = [{"v": {"x": 10, "b": 2}, "ok": True}]\nprint(sum(g["v"]["x"] + g["v"]["b"] for g in gs if g["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba a soma de pts + bonus das equipes ativas com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Score total das equipes ativas calculado! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(e[\"metricas\"][\"pts\"] + e[\"metricas\"][\"bonus\"] for e in equipes if e[\"ativa\"]))."],
        },
    ],
}
