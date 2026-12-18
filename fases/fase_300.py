# -*- coding: utf-8 -*-
"""Fase 300 — Portal da Cidade 06: consolidar agregações, ordenação e validação."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": [
            {"cod": "R1", "pts": 75, "ok": True},
            {"cod": "R2", "pts": 95, "ok": True},
            {"cod": "R3", "pts": 35, "ok": False},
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
            {"cod": "R1", "pts": 75, "ok": True},
            {"cod": "R2", "pts": 95, "ok": True},
            {"cod": "R3", "pts": 35, "ok": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba os 'cod' das rotas com ok == True em ordem decrescente de 'pts' com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "total_ok": 170, "meta": 160}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que compare total_ok >= meta e exiba o resultado com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 300,
    "titulo": "Portal da Cidade 06",
    "conceito_logica": "Consolidar soma condicional, ordenação decrescente por chave e função de validação",
    "boas_vindas_aria": "Fase 300: portal de encerramento da Cidade 06! Complete as 3 missões.",
    "missoes": [
        {
            "titulo": "Somar 'pts' das rotas com ok == True",
            "objetivo": "Use print(sum(r[\"pts\"] for r in rotas if r[\"ok\"])) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar r[\"pts\"] apenas quando r[\"ok\"] é True acumula os pontos das rotas válidas."]},
                {"titulo": "História e contexto", "paragrafos": ["Some \"pts\" das rotas com ok == True em rotas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"v": 30, "ok": True}, {"v": 20, "ok": False}]\nprint(sum(r["v"] for r in recs if r["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(r[\"pts\"] for r in rotas if r[\"ok\"]) com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pontos das rotas válidas somados! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(r[\"pts\"] for r in rotas if r[\"ok\"]))."],
        },
        {
            "titulo": "Listar 'cod' das rotas válidas em ordem decrescente de 'pts'",
            "objetivo": "Ordene válidas com sorted([r for r in rotas if r[\"ok\"]], key=lambda r: r[\"pts\"], reverse=True) e exiba os 'cod' com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar key=lambda r: r[\"pts\"] com reverse=True ordena as rotas válidas do maior para o menor."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os \"cod\" das rotas com ok == True ordenados por \"pts\" decrescente."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"id": "U", "v": 10, "ok": True}, {"id": "V", "v": 40, "ok": True}]\nord = sorted([r for r in recs if r["ok"]], key=lambda r: r["v"], reverse=True)\nprint([r["id"] for r in ord])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene as rotas válidas por \"pts\" (reverse=True) e imprima os \"cod\" com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Ranking decrescente das rotas exibido! Energia atual: {energia}.",
            "dicas": ["Filtre r[\"ok\"], ordene com key=lambda r: r[\"pts\"], reverse=True e imprima [r[\"cod\"] for r in ord]."],
        },
        {
            "titulo": "Validar meta final da Cidade 06 com função",
            "objetivo": "Defina uma função que compare total_ok >= meta e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a comparação em uma função deixa a verificação final limpa e reutilizável."]},
                {"titulo": "História e contexto", "paragrafos": ["Com total_ok = 170 e meta = 160, valide se a meta da Cidade 06 foi atingida."]},
                {"titulo": "Exemplo neutro", "exemplo": "def atingiu(atual, alvo):\n    return atual >= alvo\n\nprint(atingiu(95, 80))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com total_ok e meta e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Cidade 06 concluída com sucesso! Energia atual: {energia}.",
            "dicas": ["Defina uma função que compare total_ok >= meta e chame print(...) com o retorno."],
        },
    ],
}
