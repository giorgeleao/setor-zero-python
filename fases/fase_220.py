# -*- coding: utf-8 -*-
"""Fase 220 — Checkpoint da Cidade 05: integrar funções, filtros e métricas."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "linhas": [
            {"cod": "L1", "carga": 60, "ativa": True},
            {"cod": "L2", "carga": 95, "ativa": True},
            {"cod": "L3", "carga": 40, "ativa": False},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba os 'cod' das linhas com ativa == True e carga >= 60 usando print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "linhas": [
            {"cod": "L1", "carga": 60, "ativa": True},
            {"cod": "L2", "carga": 95, "ativa": True},
            {"cod": "L3", "carga": 40, "ativa": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Some 'carga' das linhas com ativa == True e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "carga_ativa": 155, "meta": 140}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que compare carga_ativa >= meta e exiba o resultado com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 220,
    "titulo": "Posto de Controle 05",
    "conceito_logica": "Consolidar filtro composto, soma condicional e validação por função",
    "boas_vindas_aria": "Fase 220: checkpoint da Cidade 05! Complete as 3 missões.",
    "missoes": [
        {
            "titulo": "Listar 'cod' das linhas ativas com carga >= 60",
            "objetivo": "Use print([l[\"cod\"] for l in linhas if l[\"ativa\"] and l[\"carga\"] >= 60]) para exibir os códigos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar l[\"ativa\"] and l[\"carga\"] >= 60 no filtro seleciona apenas linhas ativas com carga suficiente."]},
                {"titulo": "História e contexto", "paragrafos": ["Extraia os códigos das linhas que estejam ativas e tenham carga >= 60."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"id": "X", "ok": True, "v": 50}]\nprint([r["id"] for r in recs if r["ok"] and r["v"] >= 40])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [l[\"cod\"] for l in linhas if l[\"ativa\"] and l[\"carga\"] >= 60] com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Códigos das linhas ativas exibidos! Energia atual: {energia}.",
            "dicas": ["Escreva print([l[\"cod\"] for l in linhas if l[\"ativa\"] and l[\"carga\"] >= 60])."],
        },
        {
            "titulo": "Somar 'carga' das linhas ativas (ativa == True)",
            "objetivo": "Use print(sum(l[\"carga\"] for l in linhas if l[\"ativa\"])) para exibir a carga ativa.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar l[\"carga\"] para cada item com l[\"ativa\"] calcula o total das linhas ativas."]},
                {"titulo": "História e contexto", "paragrafos": ["Some o campo \"carga\" das linhas com ativa == True."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"v": 25, "ok": True}, {"v": 35, "ok": False}]\nprint(sum(r["v"] for r in recs if r["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(l[\"carga\"] for l in linhas if l[\"ativa\"]) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Carga ativa das linhas somada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(l[\"carga\"] for l in linhas if l[\"ativa\"]))."],
        },
        {
            "titulo": "Validar meta do Posto de Controle 05 com função",
            "objetivo": "Defina uma função que compare carga_ativa >= meta e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a comparação em uma função torna a validação clara e reutilizável."]},
                {"titulo": "História e contexto", "paragrafos": ["Com carga_ativa = 155 e meta = 140, valide se a meta foi atingida."]},
                {"titulo": "Exemplo neutro", "exemplo": "def atingiu(atual, alvo):\n    return atual >= alvo\n\nprint(atingiu(90, 80))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com carga_ativa e meta e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Posto de Controle 05 concluído! Energia atual: {energia}.",
            "dicas": ["Defina uma função que compare carga_ativa >= meta e chame print(...) com o retorno."],
        },
    ],
}
