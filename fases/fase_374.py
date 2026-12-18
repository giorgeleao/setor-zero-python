# -*- coding: utf-8 -*-
"""Fase 374 — Calcular diferença entre conjuntos com -."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "esperados": {"N1", "N2", "N3", "N4"},
        "recebidos": {"N1", "N3"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(esperados - recebidos) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "esperados": {"N1", "N2", "N3", "N4"},
        "recebidos": {"N1", "N3"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(esperados - recebidos) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 374,
    "titulo": "Pacotes Faltantes",
    "conceito_logica": "Descobrir itens ausentes com diferença de conjuntos (esperados - recebidos)",
    "boas_vindas_aria": "Fase 374: esperados - recebidos aponta exatamente quais nodos ainda não responderam.",
    "missoes": [
        {
            "titulo": "Listar pacotes faltantes com sorted(esperados - recebidos)",
            "objetivo": "Use print(sorted(esperados - recebidos)) para exibir os faltantes.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A subtração esperados - recebidos remove do primeiro conjunto tudo que já aparece no segundo."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste os nodos de esperados que ainda não estão em recebidos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y", "Z"}\nb = {"X"}\nprint(sorted(a - b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(esperados - recebidos) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pacotes faltantes listados! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(esperados - recebidos))."],
        },
        {
            "titulo": "Contar quantos pacotes faltam com len(esperados - recebidos)",
            "objetivo": "Use print(len(esperados - recebidos)) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre a diferença indica o volume de pendências restantes."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos nodos faltam responder."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y", "Z"}\nb = {"X"}\nprint(len(a - b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(esperados - recebidos) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total de pacotes faltantes exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(esperados - recebidos))."],
        },
    ],
}
