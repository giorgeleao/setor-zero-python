# -*- coding: utf-8 -*-
"""Fase 330 — Checkpoint da Cidade 07: consolidar agregação, ordenação e função."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "unidades": [
            {"id": "U1", "pts": 70, "ok": True},
            {"id": "U2", "pts": 95, "ok": True},
            {"id": "U3", "pts": 25, "ok": False},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Some 'pts' das unidades com ok == True e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "unidades": [
            {"id": "U1", "pts": 70, "ok": True},
            {"id": "U2", "pts": 95, "ok": True},
            {"id": "U3", "pts": 25, "ok": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba os 'id' das unidades com ok == True em ordem decrescente de 'pts' com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "total_ok": 165, "meta": 150}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que compare total_ok >= meta e exiba o resultado com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 330,
    "titulo": "Posto Avançado 07",
    "conceito_logica": "Consolidar soma condicional, ordenação decrescente por chave e função de validação",
    "boas_vindas_aria": "Fase 330: posto avançado da Cidade 07! Complete as 3 missões.",
    "missoes": [
        {
            "titulo": "Somar 'pts' das unidades com ok == True",
            "objetivo": "Use print(sum(u[\"pts\"] for u in unidades if u[\"ok\"])) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar u[\"pts\"] apenas quando u[\"ok\"] é True acumula os pontos das unidades válidas."]},
                {"titulo": "História e contexto", "paragrafos": ["Some \"pts\" das unidades com ok == True em unidades."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"v": 20, "ok": True}, {"v": 30, "ok": False}]\nprint(sum(r["v"] for r in recs if r["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(u[\"pts\"] for u in unidades if u[\"ok\"]) com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pontos das unidades válidas somados! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(u[\"pts\"] for u in unidades if u[\"ok\"]))."],
        },
        {
            "titulo": "Listar 'id' das unidades válidas em ordem decrescente de 'pts'",
            "objetivo": "Ordene válidas com sorted([u for u in unidades if u[\"ok\"]], key=lambda u: u[\"pts\"], reverse=True) e exiba os 'id' com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Ordenar as unidades válidas por u[\"pts\"] com reverse=True destaca os maiores scores."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os \"id\" das unidades válidas em ordem decrescente de \"pts\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"id": "A", "v": 15, "ok": True}, {"id": "B", "v": 45, "ok": True}]\nord = sorted([r for r in recs if r["ok"]], key=lambda r: r["v"], reverse=True)\nprint([r["id"] for r in ord])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene as unidades válidas por \"pts\" (reverse=True) e imprima os \"id\" com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Ranking das unidades válidas exibido! Energia atual: {energia}.",
            "dicas": ["Filtre u[\"ok\"], ordene com key=lambda u: u[\"pts\"], reverse=True e imprima [u[\"id\"] for u in ord]."],
        },
        {
            "titulo": "Validar meta do Posto Avançado 07 com função",
            "objetivo": "Defina uma função que compare total_ok >= meta e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a comparação em uma função torna a validação clara e reutilizável."]},
                {"titulo": "História e contexto", "paragrafos": ["Com total_ok = 165 e meta = 150, valide se a meta foi atingida."]},
                {"titulo": "Exemplo neutro", "exemplo": "def atingiu(atual, alvo):\n    return atual >= alvo\n\nprint(atingiu(85, 70))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com total_ok e meta e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Posto Avançado 07 concluído! Energia atual: {energia}.",
            "dicas": ["Defina uma função que compare total_ok >= meta e chame print(...) com o retorno."],
        },
    ],
}
