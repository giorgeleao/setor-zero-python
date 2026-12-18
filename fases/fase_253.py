# -*- coding: utf-8 -*-
"""Fase 253 — Filtrar pares chave:valor com dict comprehension."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "sensores": {"S1": 40, "S2": 85, "S3": 92, "S4": 50},
        "limite": 80,
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie {k: v for k, v in sensores.items() if v >= limite} e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "sensores": {"S1": 40, "S2": 85, "S3": 92, "S4": 50},
        "limite": 80,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba as chaves filtradas list(k for k, v in sensores.items() if v >= limite) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 253,
    "titulo": "Mapa Filtrado",
    "conceito_logica": "Selecionar subconjuntos de dicionários usando dict comprehension com if",
    "boas_vindas_aria": "Fase 253: dict comprehension com if cria um novo mapa contendo apenas os sensores em alerta.",
    "missoes": [
        {
            "titulo": "Criar dicionário com sensores >= limite (80)",
            "objetivo": "Use print({k: v for k, v in sensores.items() if v >= limite}) para exibir o mapa.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A sintaxe {k: v for k, v in sensores.items() if v >= limite} monta um dicionário só com as entradas que passam no teste."]},
                {"titulo": "História e contexto", "paragrafos": ["Filtre em sensores os itens com leitura maior ou igual a limite = 80."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"a": 10, "b": 30, "c": 5}\nprint({k: v for k, v in d.items() if v >= 20})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {k: v for k, v in sensores.items() if v >= limite} usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapa filtrado criado com sucesso! Energia atual: {energia}.",
            "dicas": ["Escreva print({k: v for k, v in sensores.items() if v >= limite})."],
        },
        {
            "titulo": "Listar chaves de sensores com valor >= limite (80)",
            "objetivo": "Use print([k for k, v in sensores.items() if v >= limite]) para exibir as chaves.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Colocar apenas k na compreensão de lista extrai somente os identificadores que atenderam ao filtro."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os nomes dos sensores com leitura >= 80."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"a": 10, "b": 30, "c": 5}\nprint([k for k, v in d.items() if v >= 20])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [k for k, v in sensores.items() if v >= limite] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Chaves dos sensores em alerta exibidas! Energia atual: {energia}.",
            "dicas": ["Escreva print([k for k, v in sensores.items() if v >= limite])."],
        },
    ],
}
