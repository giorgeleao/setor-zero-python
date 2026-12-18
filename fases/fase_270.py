# -*- coding: utf-8 -*-
"""Fase 270 — Checkpoint intermediário da Cidade 06: consolidar filtros, mapas e funções."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "unidades": [
            {"cod": "U1", "pts": 65, "ok": True},
            {"cod": "U2", "pts": 90, "ok": True},
            {"cod": "U3", "pts": 25, "ok": False},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Some 'pts' das unidades com ok == True e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "unidades": [
            {"cod": "U1", "pts": 65, "ok": True},
            {"cod": "U2", "pts": 90, "ok": True},
            {"cod": "U3", "pts": 25, "ok": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba o 'cod' da unidade com ok == True de maior 'pts' com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "pts_ok": 155, "meta": 140}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que compare pts_ok >= meta e exiba o resultado com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 270,
    "titulo": "Estação Central 06",
    "conceito_logica": "Consolidar soma condicional, seleção por chave e validação por função",
    "boas_vindas_aria": "Fase 270: estação central da Cidade 06! Complete as 3 missões.",
    "missoes": [
        {
            "titulo": "Somar 'pts' das unidades com ok == True",
            "objetivo": "Use print(sum(u[\"pts\"] for u in unidades if u[\"ok\"])) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar u[\"pts\"] apenas quando u[\"ok\"] é True acumula os pontos válidos."]},
                {"titulo": "História e contexto", "paragrafos": ["Some \"pts\" das unidades com ok == True em unidades."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"v": 30, "ok": True}, {"v": 10, "ok": False}]\nprint(sum(r["v"] for r in recs if r["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(u[\"pts\"] for u in unidades if u[\"ok\"]) com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pontos das unidades válidas somados! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(u[\"pts\"] for u in unidades if u[\"ok\"]))."],
        },
        {
            "titulo": "Exibir 'cod' da unidade válida com maior 'pts'",
            "objetivo": "Filtre ok == True em validas e exiba print(max(validas, key=lambda u: u[\"pts\"])[\"cod\"]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar max(..., key=lambda u: u[\"pts\"])[\"cod\"] sobre validas encontra a unidade líder."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre o \"cod\" da unidade com maior \"pts\" entre as que têm ok == True."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"cod": "A", "v": 20, "ok": True}, {"cod": "B", "v": 50, "ok": True}]\nprint(max(recs, key=lambda r: r["v"])["cod"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Filtre as unidades válidas e imprima o \"cod\" da de maior \"pts\" com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Unidade líder exibida! Energia atual: {energia}.",
            "dicas": ["Monte validas = [u for u in unidades if u[\"ok\"]] e imprima max(validas, key=lambda u: u[\"pts\"])[\"cod\"]."],
        },
        {
            "titulo": "Validar meta da Estação Central 06 com função",
            "objetivo": "Defina uma função que compare pts_ok >= meta e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a comparação em uma função torna a validação clara e reutilizável."]},
                {"titulo": "História e contexto", "paragrafos": ["Com pts_ok = 155 e meta = 140, valide se a meta foi atingida."]},
                {"titulo": "Exemplo neutro", "exemplo": "def atingiu(atual, alvo):\n    return atual >= alvo\n\nprint(atingiu(90, 75))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com pts_ok e meta e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Estação Central 06 concluída! Energia atual: {energia}.",
            "dicas": ["Defina uma função que compare pts_ok >= meta e chame print(...) com o retorno."],
        },
    ],
}
