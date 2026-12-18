# -*- coding: utf-8 -*-
"""Fase 172 — Verificar existência de chaves e valores em dicionários."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": {"R1": 120, "R2": 250, "R3": 90},
        "alvo": "R2",
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique 'alvo in rotas' e exiba o booleano com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": {"R1": 120, "R2": 250, "R3": 90},
        "valor_alvo": 250,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique 'valor_alvo in rotas.values()' e exiba o booleano com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 172,
    "titulo": "Consulta em Mapa",
    "conceito_logica": "Testar presença de chave com 'in dic' e de valor com 'in dic.values()'",
    "boas_vindas_aria": "Fase 172: 'chave in dic' checa chaves em tempo constante; 'val in dic.values()' checa valores.",
    "missoes": [
        {
            "titulo": "Checar se 'alvo' existe nas chaves de rotas",
            "objetivo": "Use print(alvo in rotas) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em Python, usar in diretamente em um dicionário verifica se a chave existe nele."]},
                {"titulo": "História e contexto", "paragrafos": ["Confira se alvo = \"R2\" consta como chave em rotas = {\"R1\": 120, \"R2\": 250, \"R3\": 90}."]},
                {"titulo": "Exemplo neutro", "exemplo": 'mapa = {"a": 1, "b": 2}\nchave = "b"\nprint(chave in mapa)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba alvo in rotas usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Verificação de chave concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(alvo in rotas)."],
        },
        {
            "titulo": "Checar se 'valor_alvo' aparece nos valores de rotas",
            "objetivo": "Use print(valor_alvo in rotas.values()) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Testar valor_alvo in dic.values() verifica se algum valor do dicionário coincide com valor_alvo."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se valor_alvo = 250 existe entre os valores de rotas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'mapa = {"a": 10, "b": 20}\nval = 20\nprint(val in mapa.values())'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba valor_alvo in rotas.values() usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Verificação de valor em .values() concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(valor_alvo in rotas.values())."],
        },
    ],
}
