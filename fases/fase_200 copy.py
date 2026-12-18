# -*- coding: utf-8 -*-
"""Fase 200 — Fechamento da Cidade 04: integrar coleções, métricas e funções."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "setores": [
            {"nome": "Norte", "carga": 85, "ok": True},
            {"nome": "Sul", "carga": 95, "ok": True},
            {"nome": "Leste", "carga": 50, "ok": False},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Some 'carga' dos setores com ok == True e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "setores": [
            {"nome": "Norte", "carga": 85, "ok": True},
            {"nome": "Sul", "carga": 95, "ok": True},
            {"nome": "Leste", "carga": 50, "ok": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba os 'nome' dos setores com ok == True ordenados por 'carga' decrescente com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "setor_a": ["Norte", "Sul"],
        "setor_b": ["Sul", "Oeste"],
    }


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba a união sem duplicatas com set(setor_a) | set(setor_b) usando print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m4(ctx):
    return {"energia": ctx.get("energia", 0), "total_04": 180, "meta_04": 150}


def _ver_m4(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que compare total_04 >= meta_04 e exiba o resultado com print()."
    return None


def _ef_m4(env, ini, saida):
    return int(ini.get("energia", 0)) + 20


FASE = {
    "numero": 200,
    "titulo": "Portal da Cidade 04",
    "conceito_logica": "Consolidar filtragem, ordenação por chave, conjuntos e validação por função",
    "boas_vindas_aria": "Fase 200: encerramento da Cidade 04! Complete as 4 missões finais.",
    "missoes": [
        {
            "titulo": "Somar 'carga' dos setores com ok == True",
            "objetivo": "Use print(sum(s[\"carga\"] for s in setores if s[\"ok\"])) para exibir a carga ativa.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar s[\"carga\"] apenas quando s[\"ok\"] é True calcula o total operacional válido."]},
                {"titulo": "História e contexto", "paragrafos": ["Some a \"carga\" dos setores de setores que estão com ok == True."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"v": 20, "ok": True}, {"v": 30, "ok": False}]\nprint(sum(r["v"] for r in recs if r["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(s[\"carga\"] for s in setores if s[\"ok\"]) com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Carga ativa da Cidade 04 somada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(s[\"carga\"] for s in setores if s[\"ok\"]))."],
        },
        {
            "titulo": "Listar 'nome' dos setores ativos ordenados por 'carga' decrescente",
            "objetivo": "Ordene ativos por 'carga' (reverse=True) e exiba [s[\"nome\"] for s in ordenados] com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Filtrar os ativos primeiro e ordenar por key=lambda s: s[\"carga\"] com reverse=True extrai o ranking por nome."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os nomes dos setores com ok == True do maior para o menor valor de \"carga\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"rot": "A", "v": 10, "ok": True}, {"rot": "B", "v": 30, "ok": True}]\nord = sorted([r for r in recs if r["ok"]], key=lambda r: r["v"], reverse=True)\nprint([r["rot"] for r in ord])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene os setores ativos por \"carga\" decrescente e exiba os nomes com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Ranking dos setores ativos exibido! Energia atual: {energia}.",
            "dicas": ["Filtre s[\"ok\"], ordene com sorted(..., key=lambda s: s[\"carga\"], reverse=True) e imprima os nomes."],
        },
        {
            "titulo": "Unir setor_a e setor_b em conjunto sem duplicatas",
            "objetivo": "Use print(set(setor_a) | set(setor_b)) para exibir a união dos setores.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador | entre conjuntos une todos os elementos distintos das duas listas."]},
                {"titulo": "História e contexto", "paragrafos": ["Junte setor_a = [\"Norte\", \"Sul\"] e setor_b = [\"Sul\", \"Oeste\"] sem repetição."]},
                {"titulo": "Exemplo neutro", "exemplo": 'l1 = ["a", "b"]\nl2 = ["b", "c"]\nprint(set(l1) | set(l2))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba set(setor_a) | set(setor_b) usando print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "União dos setores exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(set(setor_a) | set(setor_b))."],
        },
        {
            "titulo": "Validar fechamento da Cidade 04 com função",
            "objetivo": "Defina uma função que compare total_04 >= meta_04 e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a validação final em uma função deixa a regra reutilizável e fácil de verificar."]},
                {"titulo": "História e contexto", "paragrafos": ["Com total_04 = 180 e meta_04 = 150, valide se a meta da Cidade 04 foi atingida."]},
                {"titulo": "Exemplo neutro", "exemplo": "def atingiu(atual, alvo):\n    return atual >= alvo\n\nprint(atingiu(120, 100))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com total_04 e meta_04 e exiba com print()."]},
            ],
            "inicial": _inicial_m4,
            "verificar": _ver_m4,
            "energia_final": _ef_m4,
            "sucesso": "Cidade 04 concluída! Energia atual: {energia}.",
            "dicas": ["Defina uma função que compare total_04 >= meta_04 e chame print(...) com o retorno."],
        },
    ],
}
