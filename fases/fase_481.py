# -*- coding: utf-8 -*-
"""Fase 481 — Montar identificador composto com str.join()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "partes": ["SZ", "C10", "N1"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba '-'.join(partes) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "partes": ["SZ", "C10", "N1"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len('-'.join(partes)) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 481,
    "titulo": "Selo de Integração",
    "conceito_logica": "Concatenar segmentos com separador usando '-'.join()",
    "boas_vindas_aria": "Fase 481: '-'.join(partes) monta o código oficial do nodo.",
    "missoes": [
        {
            "titulo": "Unir partes com hífen usando '-'.join()",
            "objetivo": "Use print(\"-\".join(partes)) para exibir o identificador.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .join() une elementos de uma lista usando o delimitador escolhido."]},
                {"titulo": "História e contexto", "paragrafos": ["Monte o código unindo partes = [\"SZ\", \"C10\", \"N1\"] por '-'."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A", "B", "C"]\nprint("-".join(xs))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba \"-\".join(partes) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Selo montado! Energia atual: {energia}.",
            "dicas": ["Escreva print(\"-\".join(partes))."],
        },
        {
            "titulo": "Exibir o comprimento do selo montado",
            "objetivo": "Use print(len(\"-\".join(partes))) para exibir o tamanho.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Medir len() do identificador valida se o formato cabe no limite."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos caracteres tem o selo montado."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A", "B"]\nprint(len("-".join(xs)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(\"-\".join(partes)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Comprimento do selo exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(\"-\".join(partes)))."],
        },
    ],
}
