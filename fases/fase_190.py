# -*- coding: utf-8 -*-
"""Fase 190 — Checkpoint avançado da Cidade 04."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "unidades": [
            {"cod": "U1", "pot": 75, "ok": True},
            {"cod": "U2", "pot": 90, "ok": True},
            {"cod": "U3", "pot": 60, "ok": False},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre os 'cod' das unidades com ok == True e pot >= 70 usando list comprehension e print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "unidades": [
            {"cod": "U1", "pot": 75, "ok": True},
            {"cod": "U2", "pot": 90, "ok": True},
            {"cod": "U3", "pot": 60, "ok": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Some 'pot' das unidades com ok == True usando sum(...) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "pot_ok": 165, "meta": 150}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que compare pot_ok >= meta e exiba o resultado com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 190,
    "titulo": "Posto de Controle 04",
    "conceito_logica": "Integrar filtro composto, soma condicional e validação por função",
    "boas_vindas_aria": "Fase 190: checkpoint avançado da Cidade 04! Complete as 3 missões.",
    "missoes": [
        {
            "titulo": "Listar 'cod' das unidades com ok == True e pot >= 70",
            "objetivo": "Use print([u[\"cod\"] for u in unidades if u[\"ok\"] and u[\"pot\"] >= 70]) para exibir os códigos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar u[\"ok\"] and u[\"pot\"] >= 70 no filtro seleciona apenas unidades ativas e fortes."]},
                {"titulo": "História e contexto", "paragrafos": ["Selecione os códigos de unidades que estejam com ok == True e pot >= 70."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [{"id": "A", "ok": True, "v": 20}]\nprint([i["id"] for i in itens if i["ok"] and i["v"] >= 15])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [u[\"cod\"] for u in unidades if u[\"ok\"] and u[\"pot\"] >= 70] com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Códigos selecionados com sucesso! Energia atual: {energia}.",
            "dicas": ["Escreva print([u[\"cod\"] for u in unidades if u[\"ok\"] and u[\"pot\"] >= 70])."],
        },
        {
            "titulo": "Somar 'pot' das unidades ativas (ok == True)",
            "objetivo": "Use print(sum(u[\"pot\"] for u in unidades if u[\"ok\"])) para somar a potência ativa.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar u[\"pot\"] apenas quando u[\"ok\"] é verdadeiro ignora unidades inativas."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma de \"pot\" nas unidades com ok == True."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [{"ok": True, "v": 10}, {"ok": False, "v": 50}]\nprint(sum(i["v"] for i in itens if i["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(u[\"pot\"] for u in unidades if u[\"ok\"]) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Potência ativa somada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(u[\"pot\"] for u in unidades if u[\"ok\"]))."],
        },
        {
            "titulo": "Validar meta do posto com função",
            "objetivo": "Defina uma função que compare pot_ok >= meta e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a comparação em uma função torna a verificação clara e reutilizável."]},
                {"titulo": "História e contexto", "paragrafos": ["Com pot_ok = 165 e meta = 150, valide se a meta foi atingida."]},
                {"titulo": "Exemplo neutro", "exemplo": "def atingiu(atual, alvo):\n    return atual >= alvo\n\nprint(atingiu(80, 70))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com pot_ok e meta e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Posto de Controle 04 concluído! Energia atual: {energia}.",
            "dicas": ["Defina uma função que compare pot_ok >= meta e chame print(...) com o retorno."],
        },
    ],
}
