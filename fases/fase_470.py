# -*- coding: utf-8 -*-
"""Fase 470 — Checkpoint da Cidade 10: consolidar agregação, ordenação e validação."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "modulos": [
            {"cod": "M1", "pts": 95, "ok": True},
            {"cod": "M2", "pts": 85, "ok": True},
            {"cod": "M3", "pts": 30, "ok": False},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Some 'pts' dos módulos com ok == True e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "modulos": [
            {"cod": "M1", "pts": 95, "ok": True},
            {"cod": "M2", "pts": 85, "ok": True},
            {"cod": "M3", "pts": 30, "ok": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba os 'cod' dos módulos com ok == True em ordem decrescente de 'pts' com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "total_ok": 180, "meta": 175}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que compare total_ok >= meta e exiba o resultado com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 470,
    "titulo": "Matriz Operacional 10",
    "conceito_logica": "Consolidar soma condicional, ordenação decrescente por chave e função de validação",
    "boas_vindas_aria": "Fase 470: matriz operacional da Cidade 10! Complete as 3 missões.",
    "missoes": [
        {
            "titulo": "Somar 'pts' dos módulos com ok == True",
            "objetivo": "Use print(sum(m[\"pts\"] for m in modulos if m[\"ok\"])) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar m[\"pts\"] apenas quando m[\"ok\"] é True acumula os pontos dos módulos válidos."]},
                {"titulo": "História e contexto", "paragrafos": ["Some \"pts\" dos módulos com ok == True em modulos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"v": 35, "ok": True}, {"v": 15, "ok": False}]\nprint(sum(r["v"] for r in recs if r["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(m[\"pts\"] for m in modulos if m[\"ok\"]) com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pontos dos módulos válidos somados! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(m[\"pts\"] for m in modulos if m[\"ok\"]))."],
        },
        {
            "titulo": "Listar 'cod' dos módulos válidos em ordem decrescente de 'pts'",
            "objetivo": "Ordene válidos com sorted([m for m in modulos if m[\"ok\"]], key=lambda m: m[\"pts\"], reverse=True) e exiba os 'cod' com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Ordenar os módulos válidos por m[\"pts\"] com reverse=True destaca os maiores scores."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os \"cod\" dos módulos com ok == True ordenados por \"pts\" decrescente."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"id": "U", "v": 10, "ok": True}, {"id": "V", "v": 40, "ok": True}]\nord = sorted([r for r in recs if r["ok"]], key=lambda r: r["v"], reverse=True)\nprint([r["id"] for r in ord])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene os módulos válidos por \"pts\" (reverse=True) e imprima os \"cod\" com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Ranking decrescente dos módulos exibido! Energia atual: {energia}.",
            "dicas": ["Filtre m[\"ok\"], ordene com key=lambda m: m[\"pts\"], reverse=True e imprima [m[\"cod\"] for m in ord]."],
        },
        {
            "titulo": "Validar meta da Matriz Operacional 10 com função",
            "objetivo": "Defina uma função que compare total_ok >= meta e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a comparação em uma função torna a validação clara e reutilizável."]},
                {"titulo": "História e contexto", "paragrafos": ["Com total_ok = 180 e meta = 175, valide se a meta foi atingida."]},
                {"titulo": "Exemplo neutro", "exemplo": "def atingiu(atual, alvo):\n    return atual >= alvo\n\nprint(atingiu(95, 80))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com total_ok e meta e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Matriz Operacional 10 concluída! Energia atual: {energia}.",
            "dicas": ["Defina uma função que compare total_ok >= meta e chame print(...) com o retorno."],
        },
    ],
}
