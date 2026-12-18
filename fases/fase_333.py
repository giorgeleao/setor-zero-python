# -*- coding: utf-8 -*-
"""Fase 333 — Consultar chaves ausentes com segurança usando .get(chave, padrao)."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "config": {"porta": 8080, "timeout": 5},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Consulte config.get('retries', 3) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "config": {"porta": 8080, "timeout": 5},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba config.get('porta', 80) + config.get('retries', 3) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 333,
    "titulo": "Fallback de Chave",
    "conceito_logica": "Evitar KeyError usando valor padrão em dict.get(chave, padrao)",
    "boas_vindas_aria": "Fase 333: .get('retries', 3) devolve 3 quando a chave ainda não existe no dicionário.",
    "missoes": [
        {
            "titulo": "Consultar 'retries' em config com padrão 3 usando .get()",
            "objetivo": "Use print(config.get(\"retries\", 3)) para exibir o valor padrão.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .get(chave, padrao) retorna o valor padrão sem lançar KeyError quando a chave falta."]},
                {"titulo": "História e contexto", "paragrafos": ["Leia \"retries\" em config = {\"porta\": 8080, \"timeout\": 5} usando padrão 3."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"a": 10}\nprint(d.get("b", 5))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba config.get(\"retries\", 3) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Consulta segura com .get() concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(config.get(\"retries\", 3))."],
        },
        {
            "titulo": "Somar 'porta' com fallback de 'retries' (3)",
            "objetivo": "Use print(config.get(\"porta\", 80) + config.get(\"retries\", 3)) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar duas chamadas de .get() garante valores numéricos mesmo em configurações parciais."]},
                {"titulo": "História e contexto", "paragrafos": ["Some \"porta\" (padrão 80) e \"retries\" (padrão 3)."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"a": 10}\nprint(d.get("a", 0) + d.get("b", 5))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba config.get(\"porta\", 80) + config.get(\"retries\", 3) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma com fallback exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(config.get(\"porta\", 80) + config.get(\"retries\", 3))."],
        },
    ],
}
