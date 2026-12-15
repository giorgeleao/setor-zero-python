# -*- coding: utf-8 -*-
"""Fase 119 — Inicializar e atualizar dicionários de estado com segurança."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "chaves": ["setor_a", "setor_b", "setor_c"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie um dicionário {k: 0 for k in chaves} (ou similar) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "chaves": ["setor_a", "setor_b", "setor_c"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Inicialize o dicionário com 0, atualize uma chave e exiba o dicionário com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 119,
    "titulo": "Matriz de Estado",
    "conceito_logica": "Criar dicionários iniciais com dict comprehension e atualizar chaves",
    "boas_vindas_aria": "Fase 119: preparar um dicionário zerado para todas as chaves evita surpresas depois.",
    "missoes": [
        {
            "titulo": "Criar dicionário inicializado com 0 para cada chave",
            "objetivo": "Use estado = {k: 0 for k in chaves} e exiba estado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dict comprehension ({k: 0 for k in chaves}) cria rapidamente um dicionário com valor inicial padrão para cada chave."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista chaves tem [\"setor_a\", \"setor_b\", \"setor_c\"]. Crie o mapa inicial zerado."]},
                {"titulo": "Exemplo neutro", "exemplo": 'nomes = ["a", "b"]\nini = {n: 0 for n in nomes}\nprint(ini)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Crie estado = {k: 0 for k in chaves} e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Dicionário inicial criado! Energia atual: {energia}.",
            "dicas": ["Use {k: 0 for k in chaves} para gerar as chaves com valor 0."],
        },
        {
            "titulo": "Atualizar um setor no dicionário inicial",
            "objetivo": "Crie estado = {k: 0 for k in chaves}, faça estado[\"setor_a\"] = 50 e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Após criar o dicionário inicial, atribuir dic[chave] = valor atualiza o estado daquela chave específica."]},
                {"titulo": "História e contexto", "paragrafos": ["Registre 50 em \"setor_a\" após inicializar o dicionário."]},
                {"titulo": "Exemplo neutro", "exemplo": 'nomes = ["a", "b"]\nd = {n: 0 for n in nomes}\nd["a"] = 10\nprint(d)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Inicialize o dicionário, atualize estado[\"setor_a\"] = 50 e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Estado de setor atualizado! Energia atual: {energia}.",
            "dicas": ["Atribua estado[\"setor_a\"] = 50 antes de chamar print(estado)."],
        },
    ],
}