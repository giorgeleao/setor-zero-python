# -*- coding: utf-8 -*-
"""Fase 132 — Ler chaves opcionais com .get() e valor padrão seguro."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "no": {"id": "N-10", "status": "ok"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use no.get('carga', 0) (ou similar) para ler uma chave opcional com padrão e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "nos": [
            {"id": "A", "carga": 50},
            {"id": "B"},
            {"id": "C", "carga": 30},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Some n.get('carga', 0) para todos os itens de nos e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 132,
    "titulo": "Chave Opcional",
    "conceito_logica": "Evitar KeyError usando .get(chave, padrao) em dicionários incompletos",
    "boas_vindas_aria": "Fase 132: nem todo registro traz todas as chaves; .get() com padrão evita erros.",
    "missoes": [
        {
            "titulo": "Ler 'carga' ausente em no usando .get('carga', 0)",
            "objetivo": "Use print(no.get(\"carga\", 0)) para obter o valor padrão quando a chave não existe.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Quando uma chave não existe no dicionário, dic.get(chave, padrao) devolve padrao sem lançar KeyError."]},
                {"titulo": "História e contexto", "paragrafos": ["O dicionário no tem apenas \"id\" e \"status\". Consulte \"carga\" com padrão 0."]},
                {"titulo": "Exemplo neutro", "exemplo": 'item = {"nome": "X"}\nprint(item.get("pontos", 0))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba no.get(\"carga\", 0) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Leitura segura com .get() concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(no.get(\"carga\", 0))."],
        },
        {
            "titulo": "Somar 'carga' em lista de nós com .get('carga', 0)",
            "objetivo": "Use print(sum(n.get(\"carga\", 0) for n in nos)) para somar mesmo com chaves faltando.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar .get(chave, 0) dentro de sum() permite somar campos opcionais em listas de dicionários."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista nos tem itens com e sem a chave \"carga\". Some todos com padrão 0."]},
                {"titulo": "Exemplo neutro", "exemplo": 'lista = [{"v": 10}, {}, {"v": 5}]\nprint(sum(x.get("v", 0) for x in lista))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Calcule e exiba sum(n.get(\"carga\", 0) for n in nos) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma resiliente de campos opcionais feita! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(n.get(\"carga\", 0) for n in nos))."],
        },
    ],
}