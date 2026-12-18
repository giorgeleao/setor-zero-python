# -*- coding: utf-8 -*-
"""Fase 260 — Checkpoint inicial da Cidade 06: consolidar mapas, filtros e funções."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "nodos": [
            {"id": "N1", "pts": 55, "ativo": True},
            {"id": "N2", "pts": 85, "ativo": True},
            {"id": "N3", "pts": 35, "ativo": False},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Some 'pts' dos nodos com ativo == True e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "nodos": [
            {"id": "N1", "pts": 55, "ativo": True},
            {"id": "N2", "pts": 85, "ativo": True},
            {"id": "N3", "pts": 35, "ativo": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba os 'id' dos nodos com ativo == True em ordem alfabética com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "pts_ativos": 140, "meta": 120}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que compare pts_ativos >= meta e exiba o resultado com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 260,
    "titulo": "Posto de Controle 06",
    "conceito_logica": "Consolidar soma condicional, ordenação de códigos e função de validação",
    "boas_vindas_aria": "Fase 260: checkpoint inicial da Cidade 06! Complete as 3 missões.",
    "missoes": [
        {
            "titulo": "Somar 'pts' dos nodos ativos",
            "objetivo": "Use print(sum(n[\"pts\"] for n in nodos if n[\"ativo\"])) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar n[\"pts\"] apenas quando n[\"ativo\"] é True acumula a pontuação ativa."]},
                {"titulo": "História e contexto", "paragrafos": ["Some \"pts\" dos nodos com ativo == True em nodos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"v": 25, "ok": True}, {"v": 15, "ok": False}]\nprint(sum(r["v"] for r in recs if r["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(n[\"pts\"] for n in nodos if n[\"ativo\"]) com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pontos dos nodos ativos somados! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(n[\"pts\"] for n in nodos if n[\"ativo\"]))."],
        },
        {
            "titulo": "Listar 'id' dos nodos ativos em ordem alfabética",
            "objetivo": "Use print(sorted(n[\"id\"] for n in nodos if n[\"ativo\"])) para exibir os códigos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar sorted() sobre os ids filtrados organiza a lista em ordem alfabética."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste os \"id\" dos nodos ativos ordenados de A a Z."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"id": "B", "ok": True}, {"id": "A", "ok": True}]\nprint(sorted(r["id"] for r in recs if r["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(n[\"id\"] for n in nodos if n[\"ativo\"]) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "IDs dos nodos ativos ordenados! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(n[\"id\"] for n in nodos if n[\"ativo\"]))."],
        },
        {
            "titulo": "Validar meta do Posto de Controle 06 com função",
            "objetivo": "Defina uma função que compare pts_ativos >= meta e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a comparação em uma função torna a validação clara e reutilizável."]},
                {"titulo": "História e contexto", "paragrafos": ["Com pts_ativos = 140 e meta = 120, valide se a meta foi atingida."]},
                {"titulo": "Exemplo neutro", "exemplo": "def atingiu(atual, alvo):\n    return atual >= alvo\n\nprint(atingiu(85, 70))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com pts_ativos e meta e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Posto de Controle 06 concluído! Energia atual: {energia}.",
            "dicas": ["Defina uma função que compare pts_ativos >= meta e chame print(...) com o retorno."],
        },
    ],
}
