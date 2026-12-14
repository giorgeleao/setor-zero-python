# -*- coding: utf-8 -*-
"""Fase 17 — Organizar dados em dicionários com chave e valor."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "reator": {"nome": "Nucleo 1", "potencia": 85},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Acesse um valor do dicionário reator (ex.: reator['nome']) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "reator": {"nome": "Nucleo 1", "potencia": 85},
    }


def _ver_m2(arvore, saida, env, ini):
    r = env.get("reator", {})
    if not isinstance(r, dict) or not saida.strip():
        return "Atualize ou exiba informações do dicionário reator usando print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 17,
    "titulo": "Ficha do Reator",
    "conceito_logica": "Guardar dados nomeados em dicionários usando chaves",
    "boas_vindas_aria": "Fase 17: dicionários guardam pares de chave e valor, como etiquetas.",
    "missoes": [
        {
            "titulo": "Ler valor por chave no dicionário",
            "objetivo": "Use print(reator[\"nome\"]) ou print(reator[\"potencia\"]) para exibir um dado do dicionário.",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Um dicionário ({...}) associa chaves (como \"nome\" e \"potencia\") a valores, acessados com dicionario[\"chave\"].",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "O dicionário reator reúne os dados atuais do núcleo: nome e potencia.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'item = {"codigo": "X1", "nivel": 3}\nprint(item["codigo"])',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Exiba o nome ou a potência do dicionário reator usando print().",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Dado lido do dicionário! Energia atual: {energia}.",
            "dicas": [
                "Use colchetes com o nome da chave entre aspas: reator[\"potencia\"].",
                "Chame print() para mostrar o valor na tela.",
            ],
        },
        {
            "titulo": "Atualizar chave e mostrar resumo",
            "objetivo": "Atualize uma chave de reator (ex.: reator[\"potencia\"] = 95) e exiba com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Assim como variáveis, valores dentro de um dicionário podem ser atualizados atribuindo a uma chave.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A potência do reator subiu e precisa ser registrada no dicionário reator.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'item = {"nivel": 3}\nitem["nivel"] = 5\nprint(item["nivel"])',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Altere reator[\"potencia\"] e mostre o valor atualizado com print().",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Ficha do reator atualizada! Energia atual: {energia}.",
            "dicas": [
                "Escreva reator[\"potencia\"] = 95 e depois print(reator[\"potencia\"]).",
                "Verifique se o nome da chave está igual ao do dicionário.",
            ],
        },
    ],
}