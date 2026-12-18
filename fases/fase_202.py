# -*- coding: utf-8 -*-
"""Fase 202 — Filtrar registros e extrair um campo em ordem."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "sensores": [
            {"id": "S1", "leitura": 55, "valido": True},
            {"id": "S2", "leitura": 95, "valido": True},
            {"id": "S3", "leitura": 80, "valido": False},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre os itens com valido == True e exiba a soma de 'leitura' com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "sensores": [
            {"id": "S1", "leitura": 55, "valido": True},
            {"id": "S2", "leitura": 95, "valido": True},
            {"id": "S3", "leitura": 80, "valido": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba os 'id' dos sensores com valido == True ordenados por 'leitura' com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 202,
    "titulo": "Leitura Válida",
    "conceito_logica": "Filtrar dicionários por campo booleano e ordenar extração por chave",
    "boas_vindas_aria": "Fase 202: descartar leituras inválidas evita distorcer totais e rankings da rede.",
    "missoes": [
        {
            "titulo": "Somar 'leitura' apenas dos sensores com valido == True",
            "objetivo": "Use print(sum(s[\"leitura\"] for s in sensores if s[\"valido\"])) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Filtrar com if s[\"valido\"] dentro de sum() soma apenas os registros válidos."]},
                {"titulo": "História e contexto", "paragrafos": ["Some o campo \"leitura\" dos sensores que estão com valido == True."]},
                {"titulo": "Exemplo neutro", "exemplo": 'regs = [{"ok": True, "v": 10}, {"ok": False, "v": 40}]\nprint(sum(r["v"] for r in regs if r["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(s[\"leitura\"] for s in sensores if s[\"valido\"]) com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Leituras válidas somadas! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(s[\"leitura\"] for s in sensores if s[\"valido\"]))."],
        },
        {
            "titulo": "Exibir 'id' dos sensores válidos ordenados por 'leitura'",
            "objetivo": "Ordene válidos com sorted([s for s in sensores if s[\"valido\"]], key=lambda s: s[\"leitura\"]) e exiba os 'id' com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Ordenar os registros filtrados com sorted(..., key=lambda s: s[\"leitura\"]) coloca os IDs na ordem da leitura."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste os \"id\" dos sensores válidos da menor para a maior \"leitura\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'regs = [{"cod": "B", "v": 20, "ok": True}, {"cod": "A", "v": 5, "ok": True}]\nord = sorted([r for r in regs if r["ok"]], key=lambda r: r["v"])\nprint([r["cod"] for r in ord])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene os sensores válidos por \"leitura\" e imprima seus \"id\" com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "IDs ordenados por leitura exibidos! Energia atual: {energia}.",
            "dicas": ["Filtre s[\"valido\"], ordene por key=lambda s: s[\"leitura\"] e imprima os [\"id\"]."],
        },
    ],
}
