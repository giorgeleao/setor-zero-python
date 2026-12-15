# -*- coding: utf-8 -*-
"""Fase 100 — Desafio Final da Cidade 02."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "usinas": [
            {"id": "U-01", "mw": 120, "operacional": True},
            {"id": "U-02", "mw": 80, "operacional": False},
            {"id": "U-03", "mw": 150, "operacional": True},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Some o 'mw' das usinas com operacional == True e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "usinas": [
            {"id": "U-01", "mw": 120, "operacional": True},
            {"id": "U-02", "mw": 80, "operacional": False},
            {"id": "U-03", "mw": 150, "operacional": True},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Identifique a usina operacional de maior 'mw' e exiba seu 'id' com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "mw_disponivel": 270, "alvo_cidade_02": 250}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função que valide mw_disponivel >= alvo_cidade_02 e exiba a confirmação com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 20


FASE = {
    "numero": 100,
    "titulo": "Núcleo da Cidade 02",
    "conceito_logica": "Integrar filtro booleano, soma, máximo por chave e função de validação",
    "boas_vindas_aria": "Fase 100: missão final da Cidade 02! Conclua as 3 etapas para desbloquear a figurinha da Cidade 02.",
    "missoes": [
        {
            "titulo": "Somar MW das usinas operacionais",
            "objetivo": "Some o campo \"mw\" das usinas com operacional == True e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Filtrar por estado operacional antes de somar mostra a potência real disponível na rede."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista usinas reúne \"U-01\", \"U-02\" e \"U-03\" com suas capacidades em MW."]},
                {"titulo": "Exemplo neutro", "exemplo": 'plantas = [{"v": 50, "on": True}, {"v": 90, "on": False}]\nprint(sum(p["v"] for p in plantas if p["on"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Some \"mw\" das usinas operacionais em usinas e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Potência operacional da Cidade 02 somada! Energia atual: {energia}.",
            "dicas": ["Use sum(u[\"mw\"] for u in usinas if u[\"operacional\"]) dentro de print()."],
        },
        {
            "titulo": "Encontrar usina operacional líder em MW",
            "objetivo": "Filtre as usinas operacionais, encontre a de maior \"mw\" e imprima seu \"id\" com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar filtragem com max(..., key=lambda ...) encontra o maior item apenas entre os válidos."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra qual usina operacional tem o maior valor de \"mw\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'plantas = [{"id": "P1", "v": 30, "on": True}, {"id": "P2", "v": 70, "on": True}]\nativas = [p for p in plantas if p["on"]]\nlider = max(ativas, key=lambda p: p["v"])\nprint(lider["id"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Filtre as operacionais, pegue a de maior \"mw\" e exiba seu \"id\" com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Usina líder da Cidade 02 identificada! Energia atual: {energia}.",
            "dicas": ["Filtre operacionais = [u for u in usinas if u[\"operacional\"]] e use max(..., key=lambda u: u[\"mw\"])."],
        },
        {
            "titulo": "Consolidar meta da Cidade 02 via função",
            "objetivo": "Crie uma função que compare mw_disponivel >= alvo_cidade_02 e exiba o status com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a validação final em uma função encerra o ciclo com regra clara e reutilizável."]},
                {"titulo": "História e contexto", "paragrafos": ["Com mw_disponivel = 270 e alvo_cidade_02 = 250, confirme se a Cidade 02 atingiu a meta."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def validar(atual, meta):\n    if atual >= meta:\n        return "Meta Atingida"\n    return "Abaixo da Meta"\n\nprint(validar(260, 250))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com mw_disponivel e alvo_cidade_02 e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Parabéns! Cidade 02 concluída com sucesso! Energia atual: {energia}.",
            "dicas": ["Defina def validar(atual, alvo): e chame print(validar(mw_disponivel, alvo_cidade_02))."],
        },
    ],
}