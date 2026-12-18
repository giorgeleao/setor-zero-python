# -*- coding: utf-8 -*-
"""Fase 416 — Coletar índices de ocorrências específicas com enumerate()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "status": ["OK", "WARN", "OK", "WARN"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [i for i, s in enumerate(status) if s == 'WARN'] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "status": ["OK", "WARN", "OK", "WARN"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len([i for i, s in enumerate(status) if s == 'WARN']) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 416,
    "titulo": "Índices de Alerta",
    "conceito_logica": "Localizar posições de itens filtrados usando enumerate() com if",
    "boas_vindas_aria": "Fase 416: saber em qual índice ocorreu 'WARN' acelera o diagnóstico.",
    "missoes": [
        {
            "titulo": "Listar os índices onde status é 'WARN'",
            "objetivo": "Use print([i for i, s in enumerate(status) if s == \"WARN\"]) para exibir os índices.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Filtrar s == \"WARN\" dentro de enumerate(status) devolve apenas os índices de alerta."]},
                {"titulo": "História e contexto", "paragrafos": ["Encontre os índices de 'WARN' em status."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A", "B", "A"]\nprint([i for i, x in enumerate(xs) if x == "B"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [i for i, s in enumerate(status) if s == \"WARN\"] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Índices de alerta localizados! Energia atual: {energia}.",
            "dicas": ["Escreva print([i for i, s in enumerate(status) if s == \"WARN\"])."],
        },
        {
            "titulo": "Contar quantos alertas 'WARN' ocorreram",
            "objetivo": "Use print(len([i for i, s in enumerate(status) if s == \"WARN\"])) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre a lista de índices resume a frequência do alerta."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos 'WARN' existem em status."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A", "B", "A"]\nprint(len([i for i, x in enumerate(xs) if x == "B"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len([i for i, s in enumerate(status) if s == \"WARN\"]) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total de alertas exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(len([i for i, s in enumerate(status) if s == \"WARN\"]))."],
        },
    ],
}
