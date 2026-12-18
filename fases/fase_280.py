# -*- coding: utf-8 -*-
"""Fase 280 — Checkpoint da Cidade 06: consolidar filtros, ordenação e funções."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "blocos": [
            {"id": "B1", "pts": 55, "ok": True},
            {"id": "B2", "pts": 85, "ok": True},
            {"id": "B3", "pts": 40, "ok": False},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Some 'pts' dos blocos com ok == True e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "blocos": [
            {"id": "B1", "pts": 55, "ok": True},
            {"id": "B2", "pts": 85, "ok": True},
            {"id": "B3", "pts": 40, "ok": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba os 'id' dos blocos com ok == True ordenados por 'pts' decrescente com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "total_ok": 140, "meta": 130}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que compare total_ok >= meta e exiba o resultado com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 280,
    "titulo": "Base Operacional 06",
    "conceito_logica": "Consolidar soma condicional, ordenação por chave e função de validação",
    "boas_vindas_aria": "Fase 280: base operacional da Cidade 06! Complete as 3 missões.",
    "missoes": [
        {
            "titulo": "Somar 'pts' dos blocos com ok == True",
            "objetivo": "Use print(sum(b[\"pts\"] for b in blocos if b[\"ok\"])) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar b[\"pts\"] apenas quando b[\"ok\"] é True acumula os pontos válidos."]},
                {"titulo": "História e contexto", "paragrafos": ["Some \"pts\" dos blocos com ok == True em blocos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"v": 20, "ok": True}, {"v": 30, "ok": False}]\nprint(sum(r["v"] for r in recs if r["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(b[\"pts\"] for b in blocos if b[\"ok\"]) com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pontos dos blocos válidos somados! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(b[\"pts\"] for b in blocos if b[\"ok\"]))."],
        },
        {
            "titulo": "Listar 'id' dos blocos válidos em ordem decrescente de 'pts'",
            "objetivo": "Ordene válidos com sorted([b for b in blocos if b[\"ok\"]], key=lambda b: b[\"pts\"], reverse=True) e exiba os 'id' com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Ordenar os blocos válidos por b[\"pts\"] com reverse=True destaca os maiores scores primeiro."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os \"id\" dos blocos com ok == True ordenados por \"pts\" decrescente."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"id": "X", "v": 15, "ok": True}, {"id": "Y", "v": 45, "ok": True}]\nord = sorted([r for r in recs if r["ok"]], key=lambda r: r["v"], reverse=True)\nprint([r["id"] for r in ord])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene os blocos válidos por \"pts\" (reverse=True) e imprima os \"id\" com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Ranking dos blocos válidos exibido! Energia atual: {energia}.",
            "dicas": ["Filtre b[\"ok\"], ordene com key=lambda b: b[\"pts\"], reverse=True e imprima [b[\"id\"] for b in ord]."],
        },
        {
            "titulo": "Validar meta da Base Operacional 06 com função",
            "objetivo": "Defina uma função que compare total_ok >= meta e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a comparação em uma função torna a validação clara e reutilizável."]},
                {"titulo": "História e contexto", "paragrafos": ["Com total_ok = 140 e meta = 130, valide se a meta foi atingida."]},
                {"titulo": "Exemplo neutro", "exemplo": "def atingiu(atual, alvo):\n    return atual >= alvo\n\nprint(atingiu(85, 70))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com total_ok e meta e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Base Operacional 06 concluída! Energia atual: {energia}.",
            "dicas": ["Defina uma função que compare total_ok >= meta e chame print(...) com o retorno."],
        },
    ],
}
