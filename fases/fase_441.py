# -*- coding: utf-8 -*-
"""Fase 441 — Dividir texto e identificar o maior segmento com max(key=len)."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "caminho": "setor/cidade09/telemetria/log"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba max(caminho.split('/'), key=len) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "caminho": "setor/cidade09/telemetria/log"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(caminho.split('/')) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 441,
    "titulo": "Segmento Dominante",
    "conceito_logica": "Fatiar caminhos com .split('/') e medir partes com key=len",
    "boas_vindas_aria": "Fase 441: max(caminho.split('/'), key=len) encontra o nível mais descritivo da rota.",
    "missoes": [
        {
            "titulo": "Exibir o segmento mais longo de caminho",
            "objetivo": "Use print(max(caminho.split(\"/\"), key=len)) para exibir o segmento.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dividir com .split(\"/\") gera as partes do caminho para comparar com key=len."]},
                {"titulo": "História e contexto", "paragrafos": ["Encontre o trecho mais longo de caminho = \"setor/cidade09/telemetria/log\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'p = "a/bloco/c"\nprint(max(p.split("/"), key=len))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba max(caminho.split(\"/\"), key=len) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Segmento dominante localizado! Energia atual: {energia}.",
            "dicas": ["Escreva print(max(caminho.split(\"/\"), key=len))."],
        },
        {
            "titulo": "Contar quantos níveis existem em caminho",
            "objetivo": "Use print(len(caminho.split(\"/\"))) para exibir o total de níveis.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() em .split(\"/\") revela a profundidade da rota."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos segmentos compõem caminho."]},
                {"titulo": "Exemplo neutro", "exemplo": 'p = "a/bloco/c"\nprint(len(p.split("/")))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(caminho.split(\"/\")) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Profundidade exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(caminho.split(\"/\")))."],
        },
    ],
}
