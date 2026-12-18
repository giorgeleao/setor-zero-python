# -*- coding: utf-8 -*-
"""Fase 277 — Ordenar registros de dicionário por valor numérico decrescente."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": [
            {"cod": "R1", "score": 60},
            {"cod": "R2", "score": 95},
            {"cod": "R3", "score": 78},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene rotas com sorted(rotas, key=lambda r: r['score'], reverse=True) e exiba os 'cod' com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": [
            {"cod": "R1", "score": 60},
            {"cod": "R2", "score": 95},
            {"cod": "R3", "score": 78},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba o 'cod' da rota líder (maior 'score') com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 277,
    "titulo": "Ranking de Rotas",
    "conceito_logica": "Ordenar dicionários por chave numérica decrescente e extrair líder",
    "boas_vindas_aria": "Fase 277: key=lambda r: r['score'] com reverse=True coloca a rota mais forte no topo.",
    "missoes": [
        {
            "titulo": "Listar 'cod' de rotas em ordem decrescente de 'score'",
            "objetivo": "Ordene com ord = sorted(rotas, key=lambda r: r[\"score\"], reverse=True) e exiba print([r[\"cod\"] for r in ord]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Ordenar com key=lambda r: r[\"score\"] e reverse=True ranqueia os dicionários do maior para o menor score."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene rotas por \"score\" decrescente e mostre os códigos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"id": "A", "v": 10}, {"id": "B", "v": 30}]\nord = sorted(recs, key=lambda r: r["v"], reverse=True)\nprint([r["id"] for r in ord])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene rotas por \"score\" decrescente e imprima os \"cod\" com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Ranking decrescente de rotas exibido! Energia atual: {energia}.",
            "dicas": ["Use sorted(rotas, key=lambda r: r[\"score\"], reverse=True) e imprima [r[\"cod\"] for r in ord]."],
        },
        {
            "titulo": "Exibir o 'cod' da rota com maior 'score' usando max()",
            "objetivo": "Use print(max(rotas, key=lambda r: r[\"score\"])[\"cod\"]) para exibir a líder.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar max(rotas, key=lambda r: r[\"score\"])[\"cod\"] extrai diretamente o código do primeiro colocado."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre o \"cod\" da rota com maior \"score\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"id": "A", "v": 10}, {"id": "B", "v": 30}]\nprint(max(recs, key=lambda r: r["v"])["id"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba max(rotas, key=lambda r: r[\"score\"])[\"cod\"] com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Rota líder identificada! Energia atual: {energia}.",
            "dicas": ["Escreva print(max(rotas, key=lambda r: r[\"score\"])[\"cod\"])."],
        },
    ],
}
