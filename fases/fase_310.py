# -*- coding: utf-8 -*-
"""Fase 310 — Checkpoint intermediário da Cidade 07: consolidar mescla, filtros e funções."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "nodos": [
            {"id": "N1", "pts": 70, "ok": True},
            {"id": "N2", "pts": 92, "ok": True},
            {"id": "N3", "pts": 30, "ok": False},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Some 'pts' dos nodos com ok == True e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "nodos": [
            {"id": "N1", "pts": 70, "ok": True},
            {"id": "N2", "pts": 92, "ok": True},
            {"id": "N3", "pts": 30, "ok": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba os 'id' dos nodos com ok == True ordenados por 'pts' decrescente com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "total_ok": 162, "meta": 150}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que compare total_ok >= meta e exiba o resultado com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 310,
    "titulo": "Estação Central 07",
    "conceito_logica": "Consolidar soma condicional, ordenação por chave e validação por função",
    "boas_vindas_aria": "Fase 310: estação central da Cidade 07! Complete as 3 missões.",
    "missoes": [
        {
            "titulo": "Somar 'pts' dos nodos com ok == True",
            "objetivo": "Use print(sum(n[\"pts\"] for n in nodos if n[\"ok\"])) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar n[\"pts\"] apenas quando n[\"ok\"] é True acumula os pontos dos nodos ativos."]},
                {"titulo": "História e contexto", "paragrafos": ["Some \"pts\" dos nodos com ok == True em nodos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"v": 25, "ok": True}, {"v": 15, "ok": False}]\nprint(sum(r["v"] for r in recs if r["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(n[\"pts\"] for n in nodos if n[\"ok\"]) com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pontos dos nodos ativos somados! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(n[\"pts\"] for n in nodos if n[\"ok\"]))."],
        },
        {
            "titulo": "Listar 'id' dos nodos ativos em ordem decrescente de 'pts'",
            "objetivo": "Ordene ativos com sorted([n for n in nodos if n[\"ok\"]], key=lambda n: n[\"pts\"], reverse=True) e exiba os 'id' com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Ordenar os nodos ativos por n[\"pts\"] com reverse=True destaca os maiores scores."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os \"id\" dos nodos com ok == True em ordem decrescente de \"pts\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"id": "A", "v": 20, "ok": True}, {"id": "B", "v": 50, "ok": True}]\nord = sorted([r for r in recs if r["ok"]], key=lambda r: r["v"], reverse=True)\nprint([r["id"] for r in ord])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene os nodos ativos por \"pts\" (reverse=True) e imprima os \"id\" com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Ranking dos nodos ativos exibido! Energia atual: {energia}.",
            "dicas": ["Filtre n[\"ok\"], ordene com key=lambda n: n[\"pts\"], reverse=True e imprima [n[\"id\"] for n in ord]."],
        },
        {
            "titulo": "Validar meta da Estação Central 07 com função",
            "objetivo": "Defina uma função que compare total_ok >= meta e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a comparação em uma função torna a validação limpa e reutilizável."]},
                {"titulo": "História e contexto", "paragrafos": ["Com total_ok = 162 e meta = 150, valide se a meta foi atingida."]},
                {"titulo": "Exemplo neutro", "exemplo": "def atingiu(atual, alvo):\n    return atual >= alvo\n\nprint(atingiu(90, 75))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com total_ok e meta e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Estação Central 07 concluída! Energia atual: {energia}.",
            "dicas": ["Defina uma função que compare total_ok >= meta e chame print(...) com o retorno."],
        },
    ],
}
