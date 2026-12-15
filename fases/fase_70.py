# -*- coding: utf-8 -*-
"""Fase 70 — Desafio da Cidade 02: integrar funções, filtros e métricas."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "linhas": [
            {"id": "L1", "kw": 55, "ok": True},
            {"id": "L2", "kw": 85, "ok": True},
            {"id": "L3", "kw": 30, "ok": False},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre as linhas com ok == True e exiba os 'id's ou quantidades com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "linhas": [
            {"id": "L1", "kw": 55, "ok": True},
            {"id": "L2", "kw": 85, "ok": True},
            {"id": "L3", "kw": 30, "ok": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule a soma de 'kw' das linhas com ok == True e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "potencia_ok": 140, "meta": 120}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função de avaliação com if/else comparando potencia_ok e meta e exiba com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 70,
    "titulo": "Centro Operacional 02",
    "conceito_logica": "Integrar filtragem por chave booleana, soma e função decisória",
    "boas_vindas_aria": "Fase 70: mais um marco da Cidade 02! Complete as 3 missões do Centro Operacional.",
    "missoes": [
        {
            "titulo": "Listar linhas ativas (ok == True)",
            "objetivo": "Percorra linhas e exiba os \"id\" das linhas onde item[\"ok\"] é True usando print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Filtrar uma lista de dicionários por uma chave booleana seleciona apenas registros operacionais."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista linhas contém \"L1\", \"L2\" e \"L3\" com seus respectivos estados \"ok\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [{"cod": "A", "ok": True}, {"cod": "B", "ok": False}]\nfor i in itens:\n    if i["ok"]:\n        print(i["cod"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba os \"id\" das linhas com ok == True usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Linhas ativas exibidas! Energia atual: {energia}.",
            "dicas": ["Use if item[\"ok\"]: e print(item[\"id\"])."],
        },
        {
            "titulo": "Somar kw das linhas ativas",
            "objetivo": "Some o campo \"kw\" apenas das linhas com ok == True e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar condição de filtro com sum() permite totalizar apenas o que está em operação."]},
                {"titulo": "História e contexto", "paragrafos": ["Some \"kw\" das linhas que estão com ok == True em linhas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [{"v": 10, "ok": True}, {"v": 40, "ok": False}]\nprint(sum(i["v"] for i in itens if i["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Calcule e exiba a soma de \"kw\" das linhas ativas com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Carga ativa totalizada! Energia atual: {energia}.",
            "dicas": ["Use sum(x[\"kw\"] for x in linhas if x[\"ok\"]) dentro de print()."],
        },
        {
            "titulo": "Validar meta com função dedicada",
            "objetivo": "Crie uma função que compare potencia_ok com meta e exiba o status com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular uma comparação em função facilita reutilizar a regra em diferentes etapas."]},
                {"titulo": "História e contexto", "paragrafos": ["Com potencia_ok = 140 e meta = 120, avalie se a meta foi atingida."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def avaliar(atual, alvo):\n    return "Meta atingida" if atual >= alvo else "Abaixo"\n\nprint(avaliar(90, 100))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com potencia_ok e meta e imprima com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Centro Operacional 02 concluído! Energia atual: {energia}.",
            "dicas": ["Defina def avaliar(atual, alvo): e chame print(avaliar(potencia_ok, meta))."],
        },
    ],
}