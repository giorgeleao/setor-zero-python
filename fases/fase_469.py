# -*- coding: utf-8 -*-
"""Fase 469 — Projetar campo de registros filtrados com list comprehension."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "servicos": [
            {"id": "S1", "ativo": True},
            {"id": "S2", "ativo": False},
            {"id": "S3", "ativo": True},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [s['id'] for s in servicos if s['ativo']] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "servicos": [
            {"id": "S1", "ativo": True},
            {"id": "S2", "ativo": False},
            {"id": "S3", "ativo": True},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len([s['id'] for s in servicos if s['ativo']]) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 469,
    "titulo": "Projeção de Serviços",
    "conceito_logica": "Filtrar dicionários e projetar apenas o campo 'id' em compreensão",
    "boas_vindas_aria": "Fase 469: projetar apenas os serviços ativos simplifica o despacho de comandos.",
    "missoes": [
        {
            "titulo": "Listar os 'id' dos serviços ativos",
            "objetivo": "Use print([s[\"id\"] for s in servicos if s[\"ativo\"]]) para exibir os ids.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Compreensões permitem filtrar por s[\"ativo\"] e projetar apenas s[\"id\"]."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste os identificadores dos serviços ativos em servicos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"id": "A", "ok": True}, {"id": "B", "ok": False}]\nprint([x["id"] for x in ls if x["ok"]])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [s[\"id\"] for s in servicos if s[\"ativo\"]] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Serviços ativos listados! Energia atual: {energia}.",
            "dicas": ["Escreva print([s[\"id\"] for s in servicos if s[\"ativo\"]])."],
        },
        {
            "titulo": "Contar quantos serviços estão ativos",
            "objetivo": "Use print(len([s[\"id\"] for s in servicos if s[\"ativo\"]])) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() na projeção filtrada contabiliza serviços operacionais."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos serviços têm ativo == True."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"id": "A", "ok": True}, {"id": "B", "ok": False}]\nprint(len([x["id"] for x in ls if x["ok"]]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len([s[\"id\"] for s in servicos if s[\"ativo\"]]) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem de serviços ativos exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len([s[\"id\"] for s in servicos if s[\"ativo\"]]))."],
        },
    ],
}
