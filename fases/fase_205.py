# -*- coding: utf-8 -*-
"""Fase 205 — Aplicar all() e any() sobre os valores de um dicionário."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "checks": {"energia": True, "rede": True, "sensores": True},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique se todos os valores de checks são True usando all(checks.values()) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "checks": {"energia": True, "rede": False, "sensores": False},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique se algum valor de checks é True usando any(checks.values()) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 205,
    "titulo": "Painel de Checagens",
    "conceito_logica": "Avaliar dicionários booleanos com all(d.values()) e any(d.values())",
    "boas_vindas_aria": "Fase 205: all(d.values()) confirma se todos os sistemas estão prontos; any(d.values()) indica se há pelo menos um ativo.",
    "missoes": [
        {
            "titulo": "Confirmar se todos os itens de checks estão True com all()",
            "objetivo": "Use print(all(checks.values())) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar checks.values() para all() retorna True apenas quando todos os valores do dicionário são verdadeiros."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se todos os subsistemas em checks estão prontos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'st = {"a": True, "b": True}\nprint(all(st.values()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba all(checks.values()) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Checagem universal com all() concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(all(checks.values()))."],
        },
        {
            "titulo": "Verificar se algum item de checks está True com any()",
            "objetivo": "Use print(any(checks.values())) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar checks.values() para any() retorna True se ao menos um valor do dicionário for verdadeiro."]},
                {"titulo": "História e contexto", "paragrafos": ["Confira se existe pelo menos um subsistema ativo em checks."]},
                {"titulo": "Exemplo neutro", "exemplo": 'st = {"a": True, "b": False}\nprint(any(st.values()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba any(checks.values()) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Checagem de existência com any() concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(any(checks.values()))."],
        },
    ],
}
