# -*- coding: utf-8 -*-
"""Fase 48 — Buscar registro específico em lista de dicionários."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "catalogo": [
            {"cod": "R1", "status": "Ativo"},
            {"cod": "R2", "status": "Manutencao"},
            {"cod": "R3", "status": "Ativo"},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Busque o item com cod == 'R2' em catalogo e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "catalogo": [
            {"cod": "R1", "status": "Ativo"},
            {"cod": "R2", "status": "Manutencao"},
            {"cod": "R3", "status": "Ativo"},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função buscar(lista, codigo) que retorne o item ou 'Nao encontrado' e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 48,
    "titulo": "Localizador de Registro",
    "conceito_logica": "Implementar busca por identificador com retorno padrão",
    "boas_vindas_aria": "Fase 48: buscar um item pelo código e devolver aviso caso não exista é padrão em sistemas.",
    "missoes": [
        {
            "titulo": "Localizar código 'R2' no catálogo",
            "objetivo": "Percorra catalogo com for e exiba o status de \"R2\" usando print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Para localizar um registro por chave, percorremos a lista e comparamos item[\"cod\"] == alvo."]},
                {"titulo": "História e contexto", "paragrafos": ["Procure o módulo \"R2\" dentro da lista catalogo."]},
                {"titulo": "Exemplo neutro", "exemplo": 'lista = [{"id": 1, "ok": True}]\nfor x in lista:\n    if x["id"] == 1:\n        print(x["ok"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Encontre \"R2\" em catalogo e imprima seu status com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Registro R2 localizado! Energia atual: {energia}.",
            "dicas": ["Teste if item[\"cod\"] == \"R2\": dentro do for."],
        },
        {
            "titulo": "Criar função de busca com fallback",
            "objetivo": "Defina uma função que retorne o status se achar o código ou \"Nao encontrado\" ao final do laço.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Se o return estiver dentro do if no laço, a função encerra assim que acha; o return final só roda se nada foi encontrado."]},
                {"titulo": "História e contexto", "paragrafos": ["Teste buscar um código inexistente como \"R9\" em catalogo."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def achar(itens, alvo):\n    for it in itens:\n        if it["id"] == alvo:\n            return it["nome"]\n    return "Ausente"\n\nprint(achar([], 9))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Implemente a função de busca sobre catalogo, teste com \"R9\" e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Função de busca concluída! Energia atual: {energia}.",
            "dicas": ["Coloque return \"Nao encontrado\" fora (após) o laço for."],
        },
    ],
}