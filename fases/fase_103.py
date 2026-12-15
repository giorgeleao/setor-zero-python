# -*- coding: utf-8 -*-
"""Fase 103 — Extrair valores únicos de coleções usando set comprehension."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "eventos": [
            {"zona": "Norte", "ok": True},
            {"zona": "Sul", "ok": False},
            {"zona": "Norte", "ok": True},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Extraia o conjunto único de zonas com {e['zona'] for e in eventos} e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "eventos": [
            {"zona": "Norte", "ok": True},
            {"zona": "Sul", "ok": False},
            {"zona": "Norte", "ok": True},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba quantas zonas distintas existem usando len({e['zona'] for e in eventos}) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 103,
    "titulo": "Zonas Distintas",
    "conceito_logica": "Extrair categorias únicas de registros usando set comprehension {expr for x in seq}",
    "boas_vindas_aria": "Fase 103: usar chaves {} em compreensões cria um conjunto (set) já sem repetições.",
    "missoes": [
        {
            "titulo": "Obter conjunto de zonas únicas",
            "objetivo": "Use {e[\"zona\"] for e in eventos} e exiba o conjunto com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A sintaxe {x[\"campo\"] for x in lista} percorre os registros e guarda cada valor distinto uma única vez."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista eventos tem registros repetidos da zona \"Norte\". Descubra quais zonas participaram."]},
                {"titulo": "Exemplo neutro", "exemplo": 'logs = [{"setor": "A"}, {"setor": "B"}, {"setor": "A"}]\nprint({l["setor"] for l in logs})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Extraia as zonas únicas de eventos com set comprehension e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Zonas distintas extraídas! Energia atual: {energia}.",
            "dicas": ["Use chaves {} em vez de colchetes [] para gerar um conjunto único."],
        },
        {
            "titulo": "Contar quantas zonas distintas existem",
            "objetivo": "Use print(len({e[\"zona\"] for e in eventos})) para exibir o total de zonas únicas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre um set comprehension responde quantas categorias distintas existem nos dados."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe o número de zonas distintas registradas em eventos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'logs = [{"setor": "A"}, {"setor": "B"}, {"setor": "A"}]\nprint(len({l["setor"] for l in logs}))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Calcule e exiba len({e[\"zona\"] for e in eventos}) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total de zonas distintas calculado! Energia atual: {energia}.",
            "dicas": ["Envolva o conjunto com len(...) dentro de print()."],
        },
    ],
}