# -*- coding: utf-8 -*-
"""Fase 110 — Checkpoint da Cidade 03: consolidar agrupamento e métricas."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "registros": [
            {"zona": "Z1", "kw": 40},
            {"zona": "Z2", "kw": 75},
            {"zona": "Z1", "kw": 60},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Extraia o conjunto único de zonas com {r['zona'] for r in registros} e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "registros": [
            {"zona": "Z1", "kw": 40},
            {"zona": "Z2", "kw": 75},
            {"zona": "Z1", "kw": 60},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Some os 'kw' por 'zona' em um dicionário e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "totais": {"Z1": 100, "Z2": 75}}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Encontre a zona de maior valor em totais usando max(totais, key=totais.get) e exiba com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 110,
    "titulo": "Posto Avançado 03",
    "conceito_logica": "Integrar conjunto único, soma agrupada por chave e busca de líder",
    "boas_vindas_aria": "Fase 110: primeiro checkpoint da Cidade 03! Complete as 3 missões.",
    "missoes": [
        {
            "titulo": "Listar zonas distintas em registros",
            "objetivo": "Use {r[\"zona\"] for r in registros} e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Set comprehension extrai rapidamente todas as categorias únicas presentes em uma lista de registros."]},
                {"titulo": "História e contexto", "paragrafos": ["Identifique quais zonas aparecem em registros."]},
                {"titulo": "Exemplo neutro", "exemplo": 'dados = [{"g": "A"}, {"g": "B"}, {"g": "A"}]\nprint({d["g"] for d in dados})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba o conjunto de zonas distintas de registros com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Zonas distintas mapeadas! Energia atual: {energia}.",
            "dicas": ["Use {r[\"zona\"] for r in registros} dentro de print()."],
        },
        {
            "titulo": "Somar kw por zona em dicionário",
            "objetivo": "Acumule totais[z] = totais.get(z, 0) + kw para cada item de registros e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Agrupar e somar valores por chave consolida relatórios por região."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule quanto \"kw\" cada zona acumulou em registros."]},
                {"titulo": "Exemplo neutro", "exemplo": 'dados = [{"g": "A", "v": 10}, {"g": "A", "v": 15}]\ns = {}\nfor d in dados:\n    s[d["g"]] = s.get(d["g"], 0) + d["v"]\nprint(s)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Some \"kw\" por \"zona\" e imprima o dicionário com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma por zona concluída! Energia atual: {energia}.",
            "dicas": ["Use totais[r[\"zona\"]] = totais.get(r[\"zona\"], 0) + r[\"kw\"]."],
        },
        {
            "titulo": "Identificar zona líder em totais",
            "objetivo": "Use max(totais, key=totais.get) e exiba a zona com maior valor usando print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar key=dicionario.get dentro de max() compara as chaves pelos seus respectivos valores no dicionário."]},
                {"titulo": "História e contexto", "paragrafos": ["Com totais = {\"Z1\": 100, \"Z2\": 75}, descubra qual zona lidera."]},
                {"titulo": "Exemplo neutro", "exemplo": 'placar = {"A": 20, "B": 50}\nprint(max(placar, key=placar.get))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba max(totais, key=totais.get) com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Posto Avançado 03 concluído! Energia atual: {energia}.",
            "dicas": ["Escreva print(max(totais, key=totais.get))."],
        },
    ],
}