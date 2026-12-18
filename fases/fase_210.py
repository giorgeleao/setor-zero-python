# -*- coding: utf-8 -*-
"""Fase 210 — Primeiro checkpoint da Cidade 05: consolidar coleções e funções."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "setores": [
            {"nome": "Norte", "carga": 70, "ok": True},
            {"nome": "Sul", "carga": 90, "ok": True},
            {"nome": "Leste", "carga": 40, "ok": False},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre os 'nome' dos setores com ok == True e exiba a lista com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "setores": [
            {"nome": "Norte", "carga": 70, "ok": True},
            {"nome": "Sul", "carga": 90, "ok": True},
            {"nome": "Leste", "carga": 40, "ok": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Some 'carga' dos setores com ok == True e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "carga_ok": 160, "meta": 150}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que compare carga_ok >= meta e exiba o resultado com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 210,
    "titulo": "Posto Avançado 05",
    "conceito_logica": "Integrar extração de nomes válidos, soma condicional e validação por função",
    "boas_vindas_aria": "Fase 210: primeiro checkpoint da Cidade 05! Complete as 3 missões.",
    "missoes": [
        {
            "titulo": "Listar 'nome' dos setores com ok == True",
            "objetivo": "Use print([s[\"nome\"] for s in setores if s[\"ok\"]]) para exibir os nomes válidos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Filtrar com if s[\"ok\"] e selecionar s[\"nome\"] lista apenas os setores operacionais."]},
                {"titulo": "História e contexto", "paragrafos": ["Extraia os nomes de setores que estejam com ok == True."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"rot": "A", "ok": True}, {"rot": "B", "ok": False}]\nprint([r["rot"] for r in recs if r["ok"]])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [s[\"nome\"] for s in setores if s[\"ok\"]] com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Setores válidos listados! Energia atual: {energia}.",
            "dicas": ["Escreva print([s[\"nome\"] for s in setores if s[\"ok\"]])."],
        },
        {
            "titulo": "Somar 'carga' dos setores com ok == True",
            "objetivo": "Use print(sum(s[\"carga\"] for s in setores if s[\"ok\"])) para exibir a carga válida.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar s[\"carga\"] para cada setor com ok == True calcula o total operacional."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma de \"carga\" dos setores válidos em setores."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"v": 15, "ok": True}, {"v": 25, "ok": False}]\nprint(sum(r["v"] for r in recs if r["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(s[\"carga\"] for s in setores if s[\"ok\"]) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Carga válida somada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(s[\"carga\"] for s in setores if s[\"ok\"]))."],
        },
        {
            "titulo": "Validar meta do Posto Avançado 05 com função",
            "objetivo": "Defina uma função que compare carga_ok >= meta e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a comparação em uma função torna a validação clara e reutilizável."]},
                {"titulo": "História e contexto", "paragrafos": ["Com carga_ok = 160 e meta = 150, valide se a meta foi atingida."]},
                {"titulo": "Exemplo neutro", "exemplo": "def atingiu(atual, alvo):\n    return atual >= alvo\n\nprint(atingiu(80, 70))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com carga_ok e meta e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Posto Avançado 05 concluído! Energia atual: {energia}.",
            "dicas": ["Defina uma função que compare carga_ok >= meta e chame print(...) com o retorno."],
        },
    ],
}
