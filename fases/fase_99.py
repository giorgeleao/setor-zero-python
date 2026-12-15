# -*- coding: utf-8 -*-
"""Fase 99 — Simular ciclo de despacho e verificação antes do núcleo da Cidade 02."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "setores": [
            {"nome": "Setor A", "demanda": 60, "oferta": 75},
            {"nome": "Setor B", "demanda": 90, "oferta": 80},
            {"nome": "Setor C", "demanda": 50, "oferta": 50},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 3:
        return "Percorra setores com for e exiba cada 'nome' e se oferta >= demanda com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "setores": [
            {"nome": "Setor A", "demanda": 60, "oferta": 75},
            {"nome": "Setor B", "demanda": 90, "oferta": 80},
            {"nome": "Setor C", "demanda": 50, "oferta": 50},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Conte quantos setores têm oferta >= demanda e exiba a contagem com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 99,
    "titulo": "Pré-Núcleo 02",
    "conceito_logica": "Comparar dois campos de cada dicionário em um laço e contabilizar resultados",
    "boas_vindas_aria": "Fase 99: estamos na véspera da Fase 100 — último degrau da Cidade 02!",
    "missoes": [
        {
            "titulo": "Verificar oferta vs. demanda em cada setor",
            "objetivo": "Use for s in setores: para exibir s[\"nome\"] e s[\"oferta\"] >= s[\"demanda\"] com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Comparar dois campos do mesmo dicionário (como oferta >= demanda) avalia o equilíbrio de cada registro."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista setores traz demanda e oferta de \"Setor A\", \"Setor B\" e \"Setor C\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'nos = [{"n": "N1", "a": 10, "b": 8}]\nfor n in nos:\n    print(n["n"], n["a"] >= n["b"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Percorra setores e imprima o nome e se oferta >= demanda com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Equilíbrio de setores verificado! Energia atual: {energia}.",
            "dicas": ["Compare s[\"oferta\"] >= s[\"demanda\"] dentro do laço for."],
        },
        {
            "titulo": "Contar setores com oferta suficiente",
            "objetivo": "Conte quantos itens de setores têm oferta >= demanda e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Contar itens que atendem a uma relação entre campos resume quantos setores estão equilibrados."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra quantos setores atendem oferta >= demanda."]},
                {"titulo": "Exemplo neutro", "exemplo": 'nos = [{"a": 10, "b": 8}, {"a": 4, "b": 9}]\nqtd = sum(1 for n in nos if n["a"] >= n["b"])\nprint(qtd)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Conte os setores com oferta >= demanda e exiba o total com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem de setores equilibrados concluída! Energia atual: {energia}.",
            "dicas": ["Use sum(1 for s in setores if s[\"oferta\"] >= s[\"demanda\"]) ou um contador com for."],
        },
    ],
}