# -*- coding: utf-8 -*-
"""Fase 150 — Encerramento da Cidade 03: consolidar lógica de coleções e funções."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "setores": [
            {"nome": "Norte", "carga": 80, "ok": True},
            {"nome": "Sul", "carga": 95, "ok": True},
            {"nome": "Leste", "carga": 50, "ok": False},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre os setores com ok == True e exiba a lista ou soma de 'carga' com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "setores": [
            {"nome": "Norte", "carga": 80, "ok": True},
            {"nome": "Sul", "carga": 95, "ok": True},
            {"nome": "Leste", "carga": 50, "ok": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba o nome do setor com maior 'carga' usando max(setores, key=lambda s: s['carga'])['nome'] e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "carga_ativa": 175, "meta_cidade": 150}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que avalie carga_ativa >= meta_cidade e exiba o resultado com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 20


FASE = {
    "numero": 150,
    "titulo": "Portal da Cidade 03",
    "conceito_logica": "Integrar filtragem, busca de máximo por chave e validação final em função",
    "boas_vindas_aria": "Fase 150: encerramento da Cidade 03! Complete as 3 missões para liberar a próxima etapa.",
    "missoes": [
        {
            "titulo": "Somar carga dos setores com ok == True",
            "objetivo": "Use print(sum(s[\"carga\"] for s in setores if s[\"ok\"])) para somar cargas válidas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar sum() com condição if s[\"ok\"] calcula o total apenas dos setores ativos."]},
                {"titulo": "História e contexto", "paragrafos": ["Some o campo \"carga\" dos itens de setores que estão com ok == True."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [{"v": 10, "ok": True}, {"v": 20, "ok": False}]\nprint(sum(i["v"] for i in itens if i["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Calcule e exiba sum(s[\"carga\"] for s in setores if s[\"ok\"]) com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Carga válida da Cidade 03 somada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(s[\"carga\"] for s in setores if s[\"ok\"]))."],
        },
        {
            "titulo": "Identificar o nome do setor de maior carga",
            "objetivo": "Use topo = max(setores, key=lambda s: s[\"carga\"]) e exiba print(topo[\"nome\"]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar max(..., key=lambda s: s[\"carga\"]) retorna o dicionário de maior carga para ler seu \"nome\"."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra qual setor de setores tem a maior \"carga\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [{"rot": "A", "v": 12}, {"rot": "B", "v": 30}]\nbest = max(itens, key=lambda i: i["v"])\nprint(best["rot"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Encontre o setor de maior \"carga\" e imprima seu \"nome\" com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Setor de maior carga identificado! Energia atual: {energia}.",
            "dicas": ["Use max(setores, key=lambda s: s[\"carga\"]) e acesse [\"nome\"]."],
        },
        {
            "titulo": "Validar fechamento da Cidade 03 com função",
            "objetivo": "Defina uma função que compare carga_ativa e meta_cidade e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a validação final em uma função deixa a regra limpa e fácil de testar."]},
                {"titulo": "História e contexto", "paragrafos": ["Com carga_ativa = 175 e meta_cidade = 150, valide se a meta foi superada."]},
                {"titulo": "Exemplo neutro", "exemplo": "def meta_ok(atual, alvo):\n    return atual >= alvo\n\nprint(meta_ok(90, 80))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com carga_ativa e meta_cidade e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Cidade 03 concluída com êxito! Energia atual: {energia}.",
            "dicas": ["Defina uma função que compare carga_ativa >= meta_cidade e chame print(...) com o retorno."],
        },
    ],
}