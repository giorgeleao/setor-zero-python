# -*- coding: utf-8 -*-
"""Fase 12 — Alterar listas com append() e len()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "fila": ["Sinal A", "Sinal B"]}


def _ver_m1(arvore, saida, env, ini):
    fila = env.get("fila", [])
    if len(fila) <= len(ini.get("fila", [])):
        return "Adicione um novo item à lista fila usando fila.append(...) e exiba com print()."
    if not saida.strip():
        return "Mostre o resultado na tela usando print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "fila": ["Sinal A", "Sinal B", "Sinal C"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use print(len(fila)) para exibir quantos itens existem na lista fila."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 12,
    "titulo": "Fila Dinâmica",
    "conceito_logica": "Adicionar itens com append() e medir listas com len()",
    "boas_vindas_aria": "Fase 12: vamos fazer listas crescerem com append() e contar itens com len().",
    "missoes": [
        {
            "titulo": "Adicionar sinal com append()",
            "objetivo": "Use fila.append(...) para incluir um item na lista fila e exiba com print(fila).",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Listas podem crescer durante a execução usando o método .append(valor), que coloca o novo item no final.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "Um novo pacote chegou à fila de transmissão. Adicione-o à lista fila.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'tarefas = ["Ler"]\nt tarefas_extra = "Salvar"\ntarefas.append(tarefas_extra)\nprint(tarefas)',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Chame fila.append(...) com um novo texto e mostre a lista com print(fila).",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Item adicionado à fila! Energia atual: {energia}.",
            "dicas": [
                "Escreva fila.append(\"Sinal C\") e depois print(fila).",
                "O .append() modifica a própria lista fila.",
            ],
        },
        {
            "titulo": "Contar itens com len()",
            "objetivo": "Use print(len(fila)) para mostrar a quantidade de itens na lista fila.",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "A função len(lista) retorna quantos elementos existem dentro de uma lista.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "O painel precisa saber quantos sinais estão na lista fila neste momento.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'pacotes = ["P1", "P2"]\nprint(len(pacotes))',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Exiba o tamanho da lista fila usando print(len(fila)).",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem da fila concluída! Energia atual: {energia}.",
            "dicas": [
                "Passe a lista fila dentro de len(fila).",
                "Envolva com print(...) para ver o número na tela.",
            ],
        },
    ],
}