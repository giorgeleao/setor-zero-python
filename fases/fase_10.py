# -*- coding: utf-8 -*-
"""Fase 10 — Trabalhar com listas e percorrê-las com for."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "modulos": ["Radar", "Bomba", "Comporta"]}


def _ver_m1(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 2:
        return "Percorra a lista modulos com for e exiba os itens com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "modulos": ["Radar", "Bomba", "Comporta"]}


def _ver_m2(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 3:
        return "Percorra todos os itens de modulos com for e exiba cada um com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 10,
    "titulo": "Inspeção de Módulos",
    "conceito_logica": "Guardar vários itens em uma lista e percorrer com for",
    "boas_vindas_aria": "Fase 10: vamos percorrer listas de módulos usando for.",
    "missoes": [
        {
            "titulo": "Percorrer a lista modulos",
            "objetivo": "Use for item in modulos: e exiba cada item com print(item).",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Você aprende o que é uma lista ([...]) e como visitar cada elemento dela com um laço for.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A lista modulos contém os equipamentos do setor: [\"Radar\", \"Bomba\", \"Comporta\"].",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'sensores = ["Luz", "Som"]\nfor s in sensores:\n    print(s)',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Escreva um laço for sobre modulos e mostre os itens com print().",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Inspeção inicial concluída! Energia atual: {energia}.",
            "dicas": [
                "Use for item in modulos: seguido de print(item) indentado.",
                "Não precisa recriar modulos, ela já está pronta.",
            ],
        },
        {
            "titulo": "Exibir status completo de cada módulo",
            "objetivo": "Percorra modulos com for e imprima todos os 3 módulos (por exemplo com f-string).",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Ao percorrer uma lista com for, você pode formatar uma mensagem para cada item usando f-strings.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "Agora precisamos verificar os 3 módulos de modulos para liberar o próximo ciclo.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'itens = ["A", "B", "C"]\nfor it in itens:\n    print(f"Item: {it}")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use for sobre modulos e imprima uma linha para cada um dos 3 módulos.",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Todos os módulos checados! Energia atual: {energia}.",
            "dicas": [
                "A lista modulos tem 3 elementos, então o laço rodará 3 vezes.",
                "Use print(f\"Módulo {item} OK\") ou print(item) dentro do for.",
            ],
        },
    ],
}