# -*- coding: utf-8 -*-
"""Fase 274 — Numerar registros de dicionário com enumerate(..., start=1)."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "alertas": [
            {"cod": "AL-1", "pts": 20},
            {"cod": "AL-2", "pts": 50},
            {"cod": "AL-3", "pts": 35},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Percorra enumerate(alertas, start=1) e exiba f'{i}: {a[\"cod\"]} ({a[\"pts\"]})' com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "alertas": [
            {"cod": "AL-1", "pts": 20},
            {"cod": "AL-2", "pts": 50},
            {"cod": "AL-3", "pts": 35},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [f'{i}-{a[\"cod\"]}' for i, a in enumerate(alertas, start=1)] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 274,
    "titulo": "Alertas Numerados",
    "conceito_logica": "Combinar enumerate(..., start=1) com acesso a chaves de dicionário",
    "boas_vindas_aria": "Fase 274: enumerate() numera registros de dicionário sem alterar os dados originais.",
    "missoes": [
        {
            "titulo": "Exibir cada alerta numerado com código e pontos",
            "objetivo": "Use for i, a in enumerate(alertas, start=1): print(f\"{i}: {a['cod']} ({a['pts']})\").",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Com enumerate(alertas, start=1), i recebe o número do alerta e a acessa as chaves 'cod' e 'pts'."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste os alertas de alertas com numeração iniciando em 1."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"id": "X", "v": 10}, {"id": "Y", "v": 20}]\nfor i, r in enumerate(recs, start=1):\n    print(f"{i}: {r[\'id\']} ({r[\'v\']})")'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Percorra enumerate(alertas, start=1) e imprima cada alerta formatado."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Alertas numerados exibidos! Energia atual: {energia}.",
            "dicas": ["Use for i, a in enumerate(alertas, start=1): e chame print(...)."],
        },
        {
            "titulo": "Montar lista de etiquetas 'i-cod' com compreensão",
            "objetivo": "Use print([f\"{i}-{a['cod']}\" for i, a in enumerate(alertas, start=1)]) para exibir as etiquetas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Compreensões com enumerate(..., start=1) geram etiquetas compactas em uma única expressão."]},
                {"titulo": "História e contexto", "paragrafos": ["Crie etiquetas no formato \"1-AL-1\" para cada alerta."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"id": "X"}, {"id": "Y"}]\nprint([f"{i}-{r[\'id\']}" for i, r in enumerate(recs, start=1)])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [f\"{i}-{a['cod']}\" for i, a in enumerate(alertas, start=1)] com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Etiquetas de alertas geradas! Energia atual: {energia}.",
            "dicas": ["Escreva print([f\"{i}-{a['cod']}\" for i, a in enumerate(alertas, start=1)])."],
        },
    ],
}
