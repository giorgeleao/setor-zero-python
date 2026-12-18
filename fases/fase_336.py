# -*- coding: utf-8 -*-
"""Fase 336 — Verificar inclusão de conjuntos com .issubset()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "requeridos": {"REDE", "ENERGIA"},
        "ativos": {"REDE", "ENERGIA", "LOG"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique requeridos.issubset(ativos) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "requeridos": {"REDE", "ENERGIA"},
        "ativos": {"REDE", "ENERGIA", "LOG"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(requeridos - ativos) com print() para confirmar pendências."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 336,
    "titulo": "Cobertura Mínima",
    "conceito_logica": "Validar se requisitos estão contidos nos ativos com .issubset()",
    "boas_vindas_aria": "Fase 336: requeridos.issubset(ativos) confirma se nenhum item obrigatório ficou de fora.",
    "missoes": [
        {
            "titulo": "Verificar se requeridos é subconjunto de ativos com .issubset()",
            "objetivo": "Use print(requeridos.issubset(ativos)) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .issubset() retorna True quando todos os elementos de requeridos pertencem a ativos."]},
                {"titulo": "História e contexto", "paragrafos": ["Confira se {\"REDE\", \"ENERGIA\"} está coberto por ativos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'req = {"A"}\natv = {"A", "B"}\nprint(req.issubset(atv))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba requeridos.issubset(ativos) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Cobertura mínima verificada! Energia atual: {energia}.",
            "dicas": ["Escreva print(requeridos.issubset(ativos))."],
        },
        {
            "titulo": "Listar pendências com sorted(requeridos - ativos)",
            "objetivo": "Use print(sorted(requeridos - ativos)) para exibir os itens faltantes.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A diferença requeridos - ativos mostra o que ainda falta ativar; lista vazia indica cobertura completa."]},
                {"titulo": "História e contexto", "paragrafos": ["Confirme se há pendências entre requeridos e ativos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'req = {"A"}\natv = {"A", "B"}\nprint(sorted(req - atv))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(requeridos - ativos) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Pendências verificadas! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(requeridos - ativos))."],
        },
    ],
}
