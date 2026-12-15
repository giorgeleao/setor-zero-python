# -*- coding: utf-8 -*-
"""Fase 90 — Desafio da Cidade 02: consolidar processamento, filtro e resumo."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "unidades": [
            {"id": "U1", "kw": 70, "ok": True},
            {"id": "U2", "kw": 40, "ok": True},
            {"id": "U3", "kw": 95, "ok": False},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre as unidades com ok == True e exiba os 'id's ou quantidade com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "unidades": [
            {"id": "U1", "kw": 70, "ok": True},
            {"id": "U2", "kw": 40, "ok": True},
            {"id": "U3", "kw": 95, "ok": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule a soma de 'kw' das unidades ativas (ok == True) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "potencia_ok": 110, "meta": 100}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função que avalie potencia_ok >= meta e exiba o resultado com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 90,
    "titulo": "Torre de Comando 02",
    "conceito_logica": "Integrar filtro, soma condicional e função de verificação",
    "boas_vindas_aria": "Fase 90: reta final da Cidade 02! Complete as 3 missões da Torre de Comando.",
    "missoes": [
        {
            "titulo": "Listar unidades operacionais (ok == True)",
            "objetivo": "Percorra unidades e exiba os \"id\" das unidades onde u[\"ok\"] é True usando print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Filtrar coleções por condição booleana separa o que está ativo do que está inativo."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista unidades tem \"U1\", \"U2\" e \"U3\". Identifique as operacionais."]},
                {"titulo": "Exemplo neutro", "exemplo": 'nos = [{"cod": "N1", "ok": True}, {"cod": "N2", "ok": False}]\nfor n in nos:\n    if n["ok"]:\n        print(n["cod"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba os \"id\" das unidades com ok == True usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Unidades operacionais listadas! Energia atual: {energia}.",
            "dicas": ["Use if u[\"ok\"]: dentro do laço for u in unidades:."],
        },
        {
            "titulo": "Somar kw das unidades operacionais",
            "objetivo": "Some \"kw\" apenas das unidades com ok == True e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar com filtro embutido calcula a potência real disponível apenas nos itens ativos."]},
                {"titulo": "História e contexto", "paragrafos": ["Some \"kw\" das unidades com ok == True em unidades."]},
                {"titulo": "Exemplo neutro", "exemplo": 'nos = [{"v": 10, "ok": True}, {"v": 50, "ok": False}]\nprint(sum(n["v"] for n in nos if n["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Calcule e exiba a soma de \"kw\" das unidades com ok == True com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Potência operacional calculada! Energia atual: {energia}.",
            "dicas": ["Use sum(u[\"kw\"] for u in unidades if u[\"ok\"]) dentro de print()."],
        },
        {
            "titulo": "Confirmar meta da Torre de Comando 02",
            "objetivo": "Crie uma função que compare potencia_ok >= meta e exiba o status com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a comparação final em uma função deixa a decisão clara e reutilizável."]},
                {"titulo": "História e contexto", "paragrafos": ["Com potencia_ok = 110 e meta = 100, valide se a meta foi superada."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def checar_meta(atual, alvo):\n    return "OK" if atual >= alvo else "Pendente"\n\nprint(checar_meta(95, 100))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com potencia_ok e meta e imprima com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Torre de Comando 02 concluída! Energia atual: {energia}.",
            "dicas": ["Defina def checar_meta(atual, alvo): e chame print(checar_meta(potencia_ok, meta))."],
        },
    ],
}