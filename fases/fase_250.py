# -*- coding: utf-8 -*-
"""Fase 250 — Fechamento da Cidade 05: consolidar funções, filtros e métricas."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "setores": [
            {"nome": "Alfa", "pts": 70, "ok": True},
            {"nome": "Beta", "pts": 90, "ok": True},
            {"nome": "Gama", "pts": 40, "ok": False},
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
            {"nome": "Alfa", "pts": 70, "ok": True},
            {"nome": "Beta", "pts": 90, "ok": True},
            {"nome": "Gama", "pts": 40, "ok": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba os 'nome' dos setores com ok == True em ordem decrescente de 'pts' com print()."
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
    "numero": 250,
    "titulo": "Portal da Cidade 05",
    "conceito_logica": "Consolidar agregação condicional, ordenação decrescente por chave e função de validação",
    "boas_vindas_aria": "Fase 250: portal de encerramento da Cidade 05! Complete as 3 missões.",
    "missoes": [
        {
            "titulo": "Somar 'pts' dos setores com ok == True",
            "objetivo": "Use print(sum(s[\"pts\"] for s in setores if s[\"ok\"])) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar s[\"pts\"] apenas quando s[\"ok\"] é True acumula os pontos dos setores válidos."]},
                {"titulo": "História e contexto", "paragrafos": ["Some \"pts\" dos setores com ok == True em setores."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"v": 30, "ok": True}, {"v": 20, "ok": False}]\nprint(sum(r["v"] for r in recs if r["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(s[\"pts\"] for s in setores if s[\"ok\"]) com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pontos dos setores válidos somados! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(s[\"pts\"] for s in setores if s[\"ok\"]))."],
        },
        {
            "titulo": "Listar 'nome' dos setores válidos do maior para o menor 'pts'",
            "objetivo": "Ordene válidos com sorted([s for s in setores if s[\"ok\"]], key=lambda s: s[\"pts\"], reverse=True) e exiba os 'nome' com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar key=lambda s: s[\"pts\"] com reverse=True ordena os setores válidos do maior para o menor."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os \"nome\" dos setores com ok == True ordenados por \"pts\" decrescente."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"id": "U", "v": 10, "ok": True}, {"id": "V", "v": 40, "ok": True}]\nord = sorted([r for r in recs if r["ok"]], key=lambda r: r["v"], reverse=True)\nprint([r["id"] for r in ord])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene os setores válidos por \"pts\" (reverse=True) e imprima os \"nome\" com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Ranking decrescente dos setores exibido! Energia atual: {energia}.",
            "dicas": ["Filtre s[\"ok\"], ordene com key=lambda s: s[\"pts\"], reverse=True e imprima [s[\"nome\"] for s in ord]."],
        },
        {
            "titulo": "Validar meta final da Cidade 05 com função",
            "objetivo": "Defina uma função que compare total_ok >= meta e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a comparação em uma função deixa a verificação final limpa e reutilizável."]},
                {"titulo": "História e contexto", "paragrafos": ["Com total_ok = 160 e meta = 150, valide se a meta da Cidade 05 foi atingida."]},
                {"titulo": "Exemplo neutro", "exemplo": "def atingiu(atual, alvo):\n    return atual >= alvo\n\nprint(atingiu(95, 80))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com total_ok e meta e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Cidade 05 concluída com sucesso! Energia atual: {energia}.",
            "dicas": ["Defina uma função que compare total_ok >= meta e chame print(...) com o retorno."],
        },
    ],
}
