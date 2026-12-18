# -*- coding: utf-8 -*-
"""Fase 240 — Checkpoint da Cidade 05: consolidar coleções, chaves e funções."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "modulos": [
            {"id": "M1", "cap": 45, "ok": True},
            {"id": "M2", "cap": 75, "ok": True},
            {"id": "M3", "cap": 30, "ok": False},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Some 'cap' dos módulos com ok == True e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "modulos": [
            {"id": "M1", "cap": 45, "ok": True},
            {"id": "M2", "cap": 75, "ok": True},
            {"id": "M3", "cap": 30, "ok": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba o 'id' do módulo com maior 'cap' entre os que têm ok == True com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "cap_ok": 120, "meta": 100}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que compare cap_ok >= meta e exiba o resultado com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 240,
    "titulo": "Base Operacional 05",
    "conceito_logica": "Consolidar soma condicional, seleção de máximo por chave e validação por função",
    "boas_vindas_aria": "Fase 240: base operacional da Cidade 05! Complete as 3 missões.",
    "missoes": [
        {
            "titulo": "Somar 'cap' dos módulos com ok == True",
            "objetivo": "Use print(sum(m[\"cap\"] for m in modulos if m[\"ok\"])) para exibir a capacidade válida.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar m[\"cap\"] apenas quando m[\"ok\"] é True acumula a capacidade disponível."]},
                {"titulo": "História e contexto", "paragrafos": ["Some \"cap\" dos módulos com ok == True em modulos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"v": 20, "ok": True}, {"v": 30, "ok": False}]\nprint(sum(r["v"] for r in recs if r["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(m[\"cap\"] for m in modulos if m[\"ok\"]) com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Capacidade válida somada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(m[\"cap\"] for m in modulos if m[\"ok\"]))."],
        },
        {
            "titulo": "Exibir 'id' do módulo válido com maior 'cap'",
            "objetivo": "Filtre ok == True em validos e exiba print(max(validos, key=lambda m: m[\"cap\"])[\"id\"]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar max(..., key=lambda m: m[\"cap\"])[\"id\"] sobre validos encontra o módulo válido de maior capacidade."]},
                {"titulo": "História e contexto", "paragrafos": ["Identifique o \"id\" do módulo com maior \"cap\" entre os que têm ok == True."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"cod": "A", "v": 10, "ok": True}, {"cod": "B", "v": 40, "ok": True}]\nprint(max(recs, key=lambda r: r["v"])["cod"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Filtre os módulos com ok == True e imprima o \"id\" do de maior \"cap\" com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Módulo válido de maior capacidade exibido! Energia atual: {energia}.",
            "dicas": ["Monte validos = [m for m in modulos if m[\"ok\"]] e imprima max(validos, key=lambda m: m[\"cap\"])[\"id\"]."],
        },
        {
            "titulo": "Validar meta da Base Operacional 05 com função",
            "objetivo": "Defina uma função que compare cap_ok >= meta e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a comparação em uma função torna a validação clara e reutilizável."]},
                {"titulo": "História e contexto", "paragrafos": ["Com cap_ok = 120 e meta = 100, valide se a meta foi atingida."]},
                {"titulo": "Exemplo neutro", "exemplo": "def atingiu(atual, alvo):\n    return atual >= alvo\n\nprint(atingiu(80, 60))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com cap_ok e meta e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Base Operacional 05 concluída! Energia atual: {energia}.",
            "dicas": ["Defina uma função que compare cap_ok >= meta e chame print(...) com o retorno."],
        },
    ],
}
