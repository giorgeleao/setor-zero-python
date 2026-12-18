# -*- coding: utf-8 -*-
"""Fase 230 — Checkpoint intermediário da Cidade 05: consolidar coleções e funções."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": [
            {"cod": "R1", "pts": 50, "ok": True},
            {"cod": "R2", "pts": 80, "ok": True},
            {"cod": "R3", "pts": 30, "ok": False},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Some 'pts' das rotas com ok == True e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": [
            {"cod": "R1", "pts": 50, "ok": True},
            {"cod": "R2", "pts": 80, "ok": True},
            {"cod": "R3", "pts": 30, "ok": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba os 'cod' das rotas com ok == True ordenados por 'pts' com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "total_pts": 130, "meta": 120}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que compare total_pts >= meta e exiba o resultado com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 230,
    "titulo": "Estação Central 05",
    "conceito_logica": "Consolidar soma condicional, ordenação por chave e validação por função",
    "boas_vindas_aria": "Fase 230: estação central da Cidade 05! Complete as 3 missões.",
    "missoes": [
        {
            "titulo": "Somar 'pts' das rotas com ok == True",
            "objetivo": "Use print(sum(r[\"pts\"] for r in rotas if r[\"ok\"])) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar r[\"pts\"] apenas quando r[\"ok\"] é True acumula a pontuação válida."]},
                {"titulo": "História e contexto", "paragrafos": ["Some \"pts\" das rotas que estão com ok == True."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"v": 15, "ok": True}, {"v": 25, "ok": False}]\nprint(sum(r["v"] for r in recs if r["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(r[\"pts\"] for r in rotas if r[\"ok\"]) com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pontos válidos somados! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(r[\"pts\"] for r in rotas if r[\"ok\"]))."],
        },
        {
            "titulo": "Listar 'cod' das rotas válidas ordenados por 'pts'",
            "objetivo": "Ordene válidas com sorted([r for r in rotas if r[\"ok\"]], key=lambda r: r[\"pts\"]) e exiba [r[\"cod\"] for r in ord] com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Ordenar os registros válidos por r[\"pts\"] organiza os códigos na ordem da pontuação."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os \"cod\" das rotas com ok == True ordenados por \"pts\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"id": "B", "v": 20, "ok": True}, {"id": "A", "v": 10, "ok": True}]\nord = sorted([r for r in recs if r["ok"]], key=lambda r: r["v"])\nprint([r["id"] for r in ord])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene as rotas válidas por \"pts\" e imprima os \"cod\" com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Códigos ordenados por pontuação exibidos! Energia atual: {energia}.",
            "dicas": ["Filtre r[\"ok\"], ordene por key=lambda r: r[\"pts\"] e imprima os [\"cod\"]."],
        },
        {
            "titulo": "Validar meta da Estação Central 05 com função",
            "objetivo": "Defina uma função que compare total_pts >= meta e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a comparação em uma função torna a validação clara e reutilizável."]},
                {"titulo": "História e contexto", "paragrafos": ["Com total_pts = 130 e meta = 120, valide se a meta foi atingida."]},
                {"titulo": "Exemplo neutro", "exemplo": "def atingiu(atual, alvo):\n    return atual >= alvo\n\nprint(atingiu(75, 60))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com total_pts e meta e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Estação Central 05 concluída! Energia atual: {energia}.",
            "dicas": ["Defina uma função que compare total_pts >= meta e chame print(...) com o retorno."],
        },
    ],
}
