# -*- coding: utf-8 -*-
"""Fase 50 — Desafio Final da Cidade 01 (Setor Zero)."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "subestacoes": [
            {"nome": "Norte", "kw": 80, "ativa": True},
            {"nome": "Sul", "kw": 45, "ativa": False},
            {"nome": "Leste", "kw": 95, "ativa": True},
            {"nome": "Oeste", "kw": 60, "ativa": True},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Some o 'kw' apenas das subestacoes com ativa == True e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "subestacoes": [
            {"nome": "Norte", "kw": 80, "ativa": True},
            {"nome": "Sul", "kw": 45, "ativa": False},
            {"nome": "Leste", "kw": 95, "ativa": True},
            {"nome": "Oeste", "kw": 60, "ativa": True},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Encontre o nome da subestação ativa com maior 'kw' e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "potencia_ativa": 235, "meta_cidade": 200}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função final que valide potencia_ativa >= meta_cidade e exiba com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 20


FASE = {
    "numero": 50,
    "titulo": "Núcleo do Setor Zero",
    "conceito_logica": "Integrar filtro, agregação, ranking e função de validação",
    "boas_vindas_aria": "Fase 50: missão final da Cidade 01! Conclua as 3 etapas para conquistar a figurinha do Setor Zero.",
    "missoes": [
        {
            "titulo": "Somar potência das subestações ativas",
            "objetivo": "Calcule a soma de \"kw\" das subestacoes onde \"ativa\" é True e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar filtragem booleana com agregação (sum) resume a capacidade real de uma rede."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista subestacoes reúne as quatro bases da Cidade 01."]},
                {"titulo": "Exemplo neutro", "exemplo": 'nos = [{"v": 10, "on": True}, {"v": 50, "on": False}]\nprint(sum(n["v"] for n in nos if n["on"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Some \"kw\" apenas das subestações ativas em subestacoes e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Potência ativa totalizada! Energia atual: {energia}.",
            "dicas": ["Use sum(s[\"kw\"] for s in subestacoes if s[\"ativa\"]) dentro de print()."],
        },
        {
            "titulo": "Identificar subestação ativa líder",
            "objetivo": "Entre as subestacoes ativas, descubra a de maior \"kw\" e exiba seu \"nome\" com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Ordenar ou comparar dicionários filtrados permite identificar o líder de desempenho."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra qual subestação ativa está entregando mais energia."]},
                {"titulo": "Exemplo neutro", "exemplo": 'lista = [{"n": "A", "p": 20}, {"n": "B", "p": 50}]\nlider = sorted(lista, key=lambda x: x["p"], reverse=True)[0]\nprint(lider["n"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Filtre as subestações ativas, encontre a de maior \"kw\" e imprima seu \"nome\" com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Subestação líder identificada! Energia atual: {energia}.",
            "dicas": ["Filtre ativas = [s for s in subestacoes if s[\"ativa\"]] e ordene por \"kw\"."],
        },
        {
            "titulo": "Ativar núcleo definitivo da Cidade 01",
            "objetivo": "Crie uma função que compare potencia_ativa >= meta_cidade e exiba a confirmação com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a validação final em uma função fecha o ciclo completo de entrada, processamento e saída."]},
                {"titulo": "História e contexto", "paragrafos": ["Com potencia_ativa = 235 e meta_cidade = 200, valide a ativação total do Setor Zero!"]},
                {"titulo": "Exemplo neutro", "exemplo": 'def ativar(atual, meta):\n    if atual >= meta:\n        return "Cidade Ativa"\n    return "Insuficiente"\n\nprint(ativar(210, 200))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função de ativação, passe potencia_ativa e meta_cidade e imprima com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Parabéns! Cidade 01 (Setor Zero) concluída! Energia atual: {energia}.",
            "dicas": ["Defina a função com def, compare >= e chame print(sua_funcao(potencia_ativa, meta_cidade))."],
        },
    ],
}