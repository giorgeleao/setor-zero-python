# -*- coding: utf-8 -*-
"""Fase 351 — Validar prefixos e sufixos de códigos com .startswith() e .endswith()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "codigo": "C08-SENSOR-OK"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique codigo.startswith('C08-') e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "codigo": "C08-SENSOR-OK"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique codigo.endswith('-OK') e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 351,
    "titulo": "Selo de Origem",
    "conceito_logica": "Validar início e fim de identificadores usando .startswith() e .endswith()",
    "boas_vindas_aria": "Fase 351: bem-vindo à Cidade 08! Confira prefixos e sufixos antes de rotear.",
    "missoes": [
        {
            "titulo": "Confirmar prefixo 'C08-' em codigo com .startswith()",
            "objetivo": "Use print(codigo.startswith(\"C08-\")) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .startswith(\"C08-\") testa se o identificador pertence à Cidade 08."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se codigo = \"C08-SENSOR-OK\" começa com \"C08-\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 's = "C01-LOG"\nprint(s.startswith("C01-"))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba codigo.startswith(\"C08-\") usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Prefixo da Cidade 08 confirmado! Energia atual: {energia}.",
            "dicas": ["Escreva print(codigo.startswith(\"C08-\"))."],
        },
        {
            "titulo": "Confirmar sufixo '-OK' em codigo com .endswith()",
            "objetivo": "Use print(codigo.endswith(\"-OK\")) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .endswith(\"-OK\") verifica se o estado final do código está aprovado."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se codigo termina com \"-OK\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 's = "C01-LOG-OK"\nprint(s.endswith("-OK"))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba codigo.endswith(\"-OK\") usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Sufixo '-OK' confirmado! Energia atual: {energia}.",
            "dicas": ["Escreva print(codigo.endswith(\"-OK\"))."],
        },
    ],
}
