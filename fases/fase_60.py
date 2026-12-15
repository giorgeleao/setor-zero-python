# -*- coding: utf-8 -*-
"""Fase 60 — Checkpoint da Cidade 02: integrar estruturas e funções."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "distritos": [
            {"nome": "D1", "carga": 50, "manutencao": False},
            {"nome": "D2", "carga": 90, "manutencao": True},
            {"nome": "D3", "carga": 70, "manutencao": False},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre os distritos que NÃO estão em manutenção (not d['manutencao']) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "distritos": [
            {"nome": "D1", "carga": 50, "manutencao": False},
            {"nome": "D2", "carga": 90, "manutencao": True},
            {"nome": "D3", "carga": 70, "manutencao": False},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Some a carga dos distritos fora de manutenção e exiba o total com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "carga_livre": 120, "capacidade_max": 150}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função que calcule a margem livre (capacidade_max - carga_livre) e exiba com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 60,
    "titulo": "Controle da Cidade 02",
    "conceito_logica": "Integrar filtro booleano, soma condicional e função de margem",
    "boas_vindas_aria": "Fase 60: checkpoint da Cidade 02! Vamos consolidar tudo em 3 missões.",
    "missoes": [
        {
            "titulo": "Listar distritos disponíveis",
            "objetivo": "Use list comprehension ou for para listar os distritos com not d[\"manutencao\"] e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Negar uma condição booleana com not permite selecionar exatamente os itens livres de bloqueio."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista distritos mostra \"D1\", \"D2\" e \"D3\" e se estão em \"manutencao\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'rotas = [{"id": "A", "off": False}, {"id": "B", "off": True}]\nprint([r["id"] for r in rotas if not r["off"]])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Liste os distritos com not d[\"manutencao\"] e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Distritos disponíveis listados! Energia atual: {energia}.",
            "dicas": ["Use if not d[\"manutencao\"]: ou coloque ao final da list comprehension."],
        },
        {
            "titulo": "Somar carga dos distritos disponíveis",
            "objetivo": "Some o campo \"carga\" dos distritos onde not d[\"manutencao\"] e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar apenas os elementos que passam por uma negação lógica (not) ajuda a calcular capacidade útil."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma de \"carga\" apenas dos distritos que não estão em manutenção."]},
                {"titulo": "Exemplo neutro", "exemplo": 'rotas = [{"v": 10, "off": False}, {"v": 30, "off": True}]\nprint(sum(r["v"] for r in rotas if not r["off"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Some \"carga\" dos distritos fora de manutenção e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Carga útil somada! Energia atual: {energia}.",
            "dicas": ["Use sum(d[\"carga\"] for d in distritos if not d[\"manutencao\"]) dentro de print()."],
        },
        {
            "titulo": "Calcular margem restante com função",
            "objetivo": "Defina uma função margem(maximo, atual) que retorne maximo - atual, chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Funções pequenas tornam cálculos de margem e folga fáceis de reutilizar em outras telas."]},
                {"titulo": "História e contexto", "paragrafos": ["Com carga_livre = 120 e capacidade_max = 150, calcule a margem disponível."]},
                {"titulo": "Exemplo neutro", "exemplo": "def folga(cap, uso):\n    return cap - uso\n\nprint(folga(100, 65))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Crie a função de margem, chame com capacidade_max e carga_livre e imprima com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Checkpoint da Cidade 02 concluído! Energia atual: {energia}.",
            "dicas": ["Defina def margem(cap, uso): com return cap - uso e chame print(margem(capacidade_max, carga_livre))."],
        },
    ],
}