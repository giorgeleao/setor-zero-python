# -*- coding: utf-8 -*-
"""Fase 288 — Ordenar com critério primário e desempate via key=lambda."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "itens": [
            {"cod": "I1", "pts": 50, "ordem": 2},
            {"cod": "I2", "pts": 50, "ordem": 1},
            {"cod": "I3", "pts": 80, "ordem": 1},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene com key=lambda x: (-x['pts'], x['ordem']) e exiba os 'cod' com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "itens": [
            {"cod": "I1", "pts": 50, "ordem": 2},
            {"cod": "I2", "pts": 50, "ordem": 1},
            {"cod": "I3", "pts": 80, "ordem": 1},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba o 'cod' do primeiro item após ordenar por (-x['pts'], x['ordem']) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 288,
    "titulo": "Desempate Ordenado",
    "conceito_logica": "Aplicar chave composta (-pts, ordem) em sorted() para desempates",
    "boas_vindas_aria": "Fase 288: uma tupla em key=lambda ordena pelo primeiro campo e usa o segundo para desempatar.",
    "missoes": [
        {
            "titulo": "Ordenar itens por (-pts, ordem) e exibir os códigos",
            "objetivo": "Use ord = sorted(itens, key=lambda x: (-x[\"pts\"], x[\"ordem\"])) e exiba print([x[\"cod\"] for x in ord]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar -x[\"pts\"] ordena pontos do maior para o menor; x[\"ordem\"] desempata do menor para o maior."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene itens priorizando maior \"pts\" e desempatando por menor \"ordem\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"id": "A", "v": 10, "o": 2}, {"id": "B", "v": 10, "o": 1}]\nord = sorted(recs, key=lambda r: (-r["v"], r["o"]))\nprint([r["id"] for r in ord])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene itens com (-x[\"pts\"], x[\"ordem\"]) e imprima os \"cod\" com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Ordenação com desempate concluída! Energia atual: {energia}.",
            "dicas": ["Use key=lambda x: (-x[\"pts\"], x[\"ordem\"]) e imprima [x[\"cod\"] for x in ord]."],
        },
        {
            "titulo": "Exibir o 'cod' do primeiro item após desempate",
            "objetivo": "Ordene com (-x[\"pts\"], x[\"ordem\"]) e exiba print(ord[0][\"cod\"]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Após ordenar com chave composta, ord[0][\"cod\"] identifica o primeiro colocado."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre o código do primeiro item no ranking."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"id": "A", "v": 10, "o": 2}, {"id": "B", "v": 10, "o": 1}]\nord = sorted(recs, key=lambda r: (-r["v"], r["o"]))\nprint(ord[0]["id"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene itens e imprima ord[0][\"cod\"] com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Primeiro colocado identificado! Energia atual: {energia}.",
            "dicas": ["Monte ord com sorted(...) e chame print(ord[0][\"cod\"])."],
        },
    ],
}
