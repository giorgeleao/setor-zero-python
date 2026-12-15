# -*- coding: utf-8 -*-
"""Fase 120 — Desafio da Cidade 03: integrar agrupamento, soma e validação."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "leituras": [
            {"setor": "Norte", "kw": 60, "ok": True},
            {"setor": "Sul", "kw": 80, "ok": True},
            {"setor": "Norte", "kw": 40, "ok": False},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Some os 'kw' por 'setor' apenas das leituras com ok == True e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "leituras": [
            {"setor": "Norte", "kw": 60, "ok": True},
            {"setor": "Sul", "kw": 80, "ok": True},
            {"setor": "Norte", "kw": 40, "ok": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba o total de 'kw' válido (sum(x['kw'] for x in leituras if x['ok'])) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "total_ok": 140, "meta": 120}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função que compare total_ok e meta e exiba o resultado com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 120,
    "titulo": "Centro de Controle 03",
    "conceito_logica": "Combinar filtro booleano, agrupamento por chave e função decisória",
    "boas_vindas_aria": "Fase 120: marco importante da Cidade 03! Complete as 3 missões.",
    "missoes": [
        {
            "titulo": "Somar kw válido por setor",
            "objetivo": "Percorra leituras, considere apenas onde item[\"ok\"] é True e some kw por \"setor\" em dicionário; exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Filtrar por item[\"ok\"] antes de somar por categoria garante que apenas dados válidos entrem no agrupamento."]},
                {"titulo": "História e contexto", "paragrafos": ["Agrupe \"kw\" válido de \"Norte\" e \"Sul\" a partir de leituras."]},
                {"titulo": "Exemplo neutro", "exemplo": 'reg = [{"g": "A", "v": 10, "ok": True}, {"g": "A", "v": 20, "ok": False}]\nres = {}\nfor r in reg:\n    if r["ok"]:\n        res[r["g"]] = res.get(r["g"], 0) + r["v"]\nprint(res)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Some \"kw\" por \"setor\" apenas onde ok == True e imprima o dicionário com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Agrupamento válido concluído! Energia atual: {energia}.",
            "dicas": ["Use if item[\"ok\"]: antes de atualizar o dicionário por setor."],
        },
        {
            "titulo": "Exibir soma geral das leituras válidas",
            "objetivo": "Use print(sum(x[\"kw\"] for x in leituras if x[\"ok\"])) para mostrar o total válido.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar o campo numérico apenas onde a flag booleana é verdadeira resume a capacidade aprovada."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule o total geral de \"kw\" das leituras com ok == True."]},
                {"titulo": "Exemplo neutro", "exemplo": 'reg = [{"v": 10, "ok": True}, {"v": 20, "ok": False}]\nprint(sum(r["v"] for r in reg if r["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Calcule e exiba a soma de \"kw\" onde ok == True com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total válido exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(x[\"kw\"] for x in leituras if x[\"ok\"]))."],
        },
        {
            "titulo": "Avaliar meta com função de controle",
            "objetivo": "Crie uma função que compare total_ok e meta e exiba a situação com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a regra em uma função permite validar qualquer meta de forma padronizada."]},
                {"titulo": "História e contexto", "paragrafos": ["Com total_ok = 140 e meta = 120, informe se a meta foi cumprida."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def status_meta(val, alvo):\n    return "Cumprida" if val >= alvo else "Pendente"\n\nprint(status_meta(80, 100))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com total_ok e meta e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Centro de Controle 03 concluído! Energia atual: {energia}.",
            "dicas": ["Defina def status_meta(val, alvo): e chame print(status_meta(total_ok, meta))."],
        },
    ],
}