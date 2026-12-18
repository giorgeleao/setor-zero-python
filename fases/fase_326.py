# -*- coding: utf-8 -*-
"""Fase 326 — Projetar campos de dicionários filtrados com compreensão."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": [
            {"cod": "R1", "ativa": True, "pts": 40},
            {"cod": "R2", "ativa": False, "pts": 90},
            {"cod": "R3", "ativa": True, "pts": 60},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [r['cod'] for r in rotas if r['ativa']] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": [
            {"cod": "R1", "ativa": True, "pts": 40},
            {"cod": "R2", "ativa": False, "pts": 90},
            {"cod": "R3", "ativa": True, "pts": 60},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(r['pts'] for r in rotas if r['ativa']) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 326,
    "titulo": "Projeção Ativa",
    "conceito_logica": "Filtrar registros ativos e projetar códigos ou somar pontos",
    "boas_vindas_aria": "Fase 326: projetar apenas o campo necessário deixa a saída limpa e focada.",
    "missoes": [
        {
            "titulo": "Listar códigos das rotas com ativa == True",
            "objetivo": "Use print([r[\"cod\"] for r in rotas if r[\"ativa\"]]) para exibir os códigos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A compreensão [r[\"cod\"] for r in rotas if r[\"ativa\"]] filtra rotas ativas e extrai só o campo \"cod\"."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste os códigos das rotas ativas em rotas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"id": "A", "ok": True}, {"id": "B", "ok": False}]\nprint([x["id"] for x in ls if x["ok"]])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [r[\"cod\"] for r in rotas if r[\"ativa\"]] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Códigos das rotas ativas exibidos! Energia atual: {energia}.",
            "dicas": ["Escreva print([r[\"cod\"] for r in rotas if r[\"ativa\"]])."],
        },
        {
            "titulo": "Somar 'pts' das rotas com ativa == True",
            "objetivo": "Use print(sum(r[\"pts\"] for r in rotas if r[\"ativa\"])) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Trocar a projeção para r[\"pts\"] dentro de sum() soma apenas os pontos das rotas ativas."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma de \"pts\" das rotas ativas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"v": 10, "ok": True}, {"v": 20, "ok": False}]\nprint(sum(x["v"] for x in ls if x["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(r[\"pts\"] for r in rotas if r[\"ativa\"]) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Pontos das rotas ativas somados! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(r[\"pts\"] for r in rotas if r[\"ativa\"]))."],
        },
    ],
}
