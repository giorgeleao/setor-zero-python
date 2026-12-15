# -*- coding: utf-8 -*-
"""Fase 76 — Acumular valores por chave em um dicionário durante um laço."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "lancamentos": [
            {"setor": "Norte", "kw": 30},
            {"setor": "Sul", "kw": 45},
            {"setor": "Norte", "kw": 20},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Some os 'kw' por 'setor' em um dicionário (ex.: totais[s] = totais.get(s, 0) + kw) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "lancamentos": [
            {"setor": "Norte", "kw": 30},
            {"setor": "Sul", "kw": 45},
            {"setor": "Norte", "kw": 20},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba o total acumulado de 'Norte' ou 'Sul' usando print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 76,
    "titulo": "Soma por Setor",
    "conceito_logica": "Somar valores agrupados por chave em dicionário com .get(chave, 0)",
    "boas_vindas_aria": "Fase 76: somar valores por categoria em um dicionário é base para relatórios e dashboards.",
    "missoes": [
        {
            "titulo": "Acumular kw por setor em dicionário",
            "objetivo": "Crie totais = {}, percorra lancamentos, some totais[s] = totais.get(s, 0) + kw e exiba print(totais).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em vez de apenas contar (+1), somar (+valor) dentro de um dicionário acumula totais por chave."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista lancamentos traz vários registros para \"Norte\" e \"Sul\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'movs = [{"cat": "A", "val": 10}, {"cat": "A", "val": 5}]\nsoma = {}\nfor m in movs:\n    c = m["cat"]\n    soma[c] = soma.get(c, 0) + m["val"]\nprint(soma)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Acumule \"kw\" por \"setor\" em lancamentos e imprima o dicionário com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Totais por setor calculados! Energia atual: {energia}.",
            "dicas": ["Use totais[setor] = totais.get(setor, 0) + item[\"kw\"] dentro do for."],
        },
        {
            "titulo": "Consultar total consolidado de um setor",
            "objetivo": "Após acumular os valores de lancamentos, exiba o total de \"Norte\" com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Depois que o dicionário acumula todos os lançamentos, você acessa diretamente totais[\"Norte\"]."]},
                {"titulo": "História e contexto", "paragrafos": ["Consulte quanto \"Norte\" somou ao final dos lançamentos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'movs = [{"cat": "A", "val": 10}, {"cat": "A", "val": 5}]\nsoma = {}\nfor m in movs:\n    soma[m["cat"]] = soma.get(m["cat"], 0) + m["val"]\nprint(soma["A"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Acumule por setor e imprima o valor final de \"Norte\" com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total do setor consultado! Energia atual: {energia}.",
            "dicas": ["Imprima totais[\"Norte\"] após o término do laço for."],
        },
    ],
}