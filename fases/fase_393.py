# -*- coding: utf-8 -*-
"""Fase 393 — Extrair campos aninhados com segurança usando .get()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "eventos": [
            {"id": "E1", "meta": {"lat": 10}},
            {"id": "E2", "meta": {}},
            {"id": "E3", "meta": {"lat": 25}},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [e['meta'].get('lat', 0) for e in eventos] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "eventos": [
            {"id": "E1", "meta": {"lat": 10}},
            {"id": "E2", "meta": {}},
            {"id": "E3", "meta": {"lat": 25}},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(e['meta'].get('lat', 0) for e in eventos) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 393,
    "titulo": "Metadados Seguros",
    "conceito_logica": "Ler subchaves opcionais com .get() em listas de dicionários",
    "boas_vindas_aria": "Fase 393: e['meta'].get('lat', 0) evita falhas quando um evento omite 'lat'.",
    "missoes": [
        {
            "titulo": "Extrair 'lat' de cada evento usando 0 como padrão",
            "objetivo": "Use print([e[\"meta\"].get(\"lat\", 0) for e in eventos]) para exibir os valores.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar .get(\"lat\", 0) em e[\"meta\"] preenche lacunas com 0 sem interromper a leitura."]},
                {"titulo": "História e contexto", "paragrafos": ["Extraia \"lat\" de cada item em eventos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"m": {"x": 5}}, {"m": {}}]\nprint([i["m"].get("x", 0) for i in ls])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [e[\"meta\"].get(\"lat\", 0) for e in eventos] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Metadados extraídos com segurança! Energia atual: {energia}.",
            "dicas": ["Escreva print([e[\"meta\"].get(\"lat\", 0) for e in eventos])."],
        },
        {
            "titulo": "Somar as latitudes extraídas com sum()",
            "objetivo": "Use print(sum(e[\"meta\"].get(\"lat\", 0) for e in eventos)) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar diretamente sobre e[\"meta\"].get(\"lat\", 0) consolida o total sem lista extra."]},
                {"titulo": "História e contexto", "paragrafos": ["Some todas as latitudes em eventos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"m": {"x": 5}}, {"m": {}}]\nprint(sum(i["m"].get("x", 0) for i in ls))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(e[\"meta\"].get(\"lat\", 0) for e in eventos) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma de latitudes calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(e[\"meta\"].get(\"lat\", 0) for e in eventos))."],
        },
    ],
}
