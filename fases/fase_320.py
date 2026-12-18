# -*- coding: utf-8 -*-
"""Fase 320 — Checkpoint da Cidade 07: consolidar métricas, ordenação e validação."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "setores": [
            {"cod": "S1", "pts": 65, "ok": True},
            {"cod": "S2", "pts": 95, "ok": True},
            {"cod": "S3", "pts": 35, "ok": False},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Some 'pts' dos setores com ok == True e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "setores": [
            {"cod": "S1", "pts": 65, "ok": True},
            {"cod": "S2", "pts": 95, "ok": True},
            {"cod": "S3", "pts": 35, "ok": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba os 'cod' dos setores com ok == True em ordem decrescente de 'pts' com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "total_ok": 160, "meta": 150}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que compare total_ok >= meta e exiba o resultado com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 320,
    "titulo": "Base Operacional 07",
    "conceito_logica": "Consolidar soma condicional, ordenação por chave e função de validação",
    "boas_vindas_aria": "Fase 320: base operacional da Cidade 07! Complete as 3 missões.",
    "missoes": [
        {
            "titulo": "Somar 'pts' dos setores com ok == True",
            "objetivo": "Use print(sum(s[\"pts\"] for s in setores if s[\"ok\"])) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar s[\"pts\"] apenas quando s[\"ok\"] é True acumula os pontos dos setores válidos."]},
                {"titulo": "História e contexto", "paragrafos": ["Some \"pts\" dos setores com ok == True em setores."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"v": 20, "ok": True}, {"v": 30, "ok": False}]\nprint(sum(r["v"] for r in recs if r["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(s[\"pts\"] for s in setores if s[\"ok\"]) com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pontos dos setores válidos somados! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(s[\"pts\"] for s in setores if s[\"ok\"]))."],
        },
        {
            "titulo": "Listar 'cod' dos setores válidos em ordem decrescente de 'pts'",
            "objetivo": "Ordene válidos com sorted([s for s in setores if s[\"ok\"]], key=lambda s: s[\"pts\"], reverse=True) e exiba os 'cod' com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Ordenar os setores válidos por s[\"pts\"] com reverse=True destaca os maiores scores."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os \"cod\" dos setores válidos em ordem decrescente de \"pts\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"id": "X", "v": 15, "ok": True}, {"id": "Y", "v": 45, "ok": True}]\nord = sorted([r for r in recs if r["ok"]], key=lambda r: r["v"], reverse=True)\nprint([r["id"] for r in ord])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene os setores válidos por \"pts\" (reverse=True) e imprima os \"cod\" com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Ranking dos setores válidos exibido! Energia atual: {energia}.",
            "dicas": ["Filtre s[\"ok\"], ordene com key=lambda s: s[\"pts\"], reverse=True e imprima [s[\"cod\"] for s in ord]."],
        },
        {
            "titulo": "Validar meta da Base Operacional 07 com função",
            "objetivo": "Defina uma função que compare total_ok >= meta e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a comparação em uma função torna a validação clara e reutilizável."]},
                {"titulo": "História e contexto", "paragrafos": ["Com total_ok = 160 e meta = 150, valide se a meta foi atingida."]},
                {"titulo": "Exemplo neutro", "exemplo": "def atingiu(atual, alvo):\n    return atual >= alvo\n\nprint(atingiu(85, 70))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com total_ok e meta e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Base Operacional 07 concluída! Energia atual: {energia}.",
            "dicas": ["Defina uma função que compare total_ok >= meta e chame print(...) com o retorno."],
        },
    ],
}
