# -*- coding: utf-8 -*-
"""Fase 299 — Pré-portal da Cidade 06: validar prontidão com funções e all()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "checks": [
            {"nome": "rede", "ok": True},
            {"nome": "dados", "ok": True},
            {"nome": "energia", "ok": True},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina prontidao_ok(itens) retornando all(c['ok'] for c in itens), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "checks": [
            {"nome": "rede", "ok": True},
            {"nome": "dados", "ok": True},
            {"nome": "energia", "ok": True},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [c['nome'] for c in checks if c['ok']] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 299,
    "titulo": "Pré-Portal 06",
    "conceito_logica": "Encapsular verificação de prontidão com all() e listar checagens aprovadas",
    "boas_vindas_aria": "Fase 299: última etapa antes do portal da Cidade 06! Confirme a prontidão.",
    "missoes": [
        {
            "titulo": "Criar prontidao_ok(itens) usando all(c['ok'] for c in itens)",
            "objetivo": "Defina prontidao_ok(itens) retornando all(c[\"ok\"] for c in itens), chame com checks e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular all(c[\"ok\"] for c in itens) em uma função valida se todas as checagens passaram."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se todos os itens de checks estão aprovados."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def tudo_ok(xs):\n    return all(x["ok"] for x in xs)\n\nprint(tudo_ok([{"ok": True}, {"ok": True}]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina prontidao_ok(itens), chame com checks e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Prontidão validada pela função! Energia atual: {energia}.",
            "dicas": ["Retorne all(c[\"ok\"] for c in itens) e chame print(prontidao_ok(checks))."],
        },
        {
            "titulo": "Listar nomes das checagens aprovadas com compreensão",
            "objetivo": "Use print([c[\"nome\"] for c in checks if c[\"ok\"]]) para exibir os nomes.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Filtrar c[\"ok\"] na compreensão extrai o nome de cada checagem aprovada."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste os nomes das checagens aprovadas em checks."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = [{"n": "a", "ok": True}, {"n": "b", "ok": False}]\nprint([x["n"] for x in xs if x["ok"]])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [c[\"nome\"] for c in checks if c[\"ok\"]] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Checagens aprovadas listadas! Energia atual: {energia}.",
            "dicas": ["Escreva print([c[\"nome\"] for c in checks if c[\"ok\"]])."],
        },
    ],
}
