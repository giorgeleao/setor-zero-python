# -*- coding: utf-8 -*-
"""Fase 180 — Checkpoint da Cidade 04: consolidar dicionários, ordenação e funções."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "nodos": [
            {"id": "D1", "carga": 85},
            {"id": "D2", "carga": 40},
            {"id": "D3", "carga": 95},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene nodos por 'carga' decrescente com sorted(nodos, key=lambda n: n['carga'], reverse=True) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "nodos": [
            {"id": "D1", "carga": 85},
            {"id": "D2", "carga": 40},
            {"id": "D3", "carga": 95},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Some a 'carga' de todos os nodos com sum(n['carga'] for n in nodos) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "carga_total": 220, "meta": 200}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que compare carga_total >= meta e exiba o resultado com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 180,
    "titulo": "Centro de Controle 04",
    "conceito_logica": "Consolidar ordenação de registros, soma de campos e validação por função",
    "boas_vindas_aria": "Fase 180: checkpoint da Cidade 04! Complete as 3 missões.",
    "missoes": [
        {
            "titulo": "Ordenar nodos por 'carga' do maior para o menor",
            "objetivo": "Use print(sorted(nodos, key=lambda n: n[\"carga\"], reverse=True)) para exibir o ranking.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Ordenar dicionários por key=lambda n: n[\"carga\"] com reverse=True coloca os maiores valores no topo."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene nodos = [{\"id\": \"D1\", \"carga\": 85}, {\"id\": \"D2\", \"carga\": 40}, {\"id\": \"D3\", \"carga\": 95}] por carga decrescente."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"cod": "X", "v": 10}, {"cod": "Y", "v": 30}]\nprint(sorted(recs, key=lambda r: r["v"], reverse=True))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba os nodos ordenados por \"carga\" decrescente com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Ranking de nodos exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(nodos, key=lambda n: n[\"carga\"], reverse=True))."],
        },
        {
            "titulo": "Somar 'carga' de todos os nodos",
            "objetivo": "Use print(sum(n[\"carga\"] for n in nodos)) para calcular a carga total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar n[\"carga\"] para cada n em nodos consolida o total da rede."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma da chave \"carga\" em todos os nodos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"v": 10}, {"v": 30}]\nprint(sum(r["v"] for r in recs))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(n[\"carga\"] for n in nodos) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Carga total dos nodos calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(n[\"carga\"] for n in nodos))."],
        },
        {
            "titulo": "Validar meta do Centro de Controle 04 com função",
            "objetivo": "Defina uma função que compare carga_total >= meta e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a validação final em uma função mantém a regra clara e reaproveitável."]},
                {"titulo": "História e contexto", "paragrafos": ["Com carga_total = 220 e meta = 200, confirme se a meta foi atingida."]},
                {"titulo": "Exemplo neutro", "exemplo": "def atingiu(atual, alvo):\n    return atual >= alvo\n\nprint(atingiu(110, 100))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com carga_total e meta e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Centro de Controle 04 concluído! Energia atual: {energia}.",
            "dicas": ["Defina uma função que compare carga_total >= meta e chame print(...) com o retorno."],
        },
    ],
}
