# -*- coding: utf-8 -*-
"""Fase 01 — Primeiro comando na tela com print()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "setor": "Setor Zero"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use print(...) com um texto entre aspas para enviar uma mensagem."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0)}


def _ver_m2(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 2:
        return "Envie pelo menos duas linhas na tela usando dois comandos print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 1,
    "titulo": "Sinal de Vida",
    "conceito_logica": "Exibir mensagens na tela com print() e aspas",
    "boas_vindas_aria": "Fase 1: vamos acender a comunicação do Setor Zero com print() em 2 missões.",
    "missoes": [
        {
            "titulo": "Enviar primeiro sinal",
            "objetivo": "Use print() com um texto entre aspas para transmitir um sinal inicial.",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Nesta fase você aprende a mostrar mensagens na tela com print() e colocar textos entre aspas simples ('...') ou duplas (\"...\").",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "Os terminais do Setor Zero estão escuros. A ARIA precisa confirmar que o canal de saída funciona.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'print("Teste de comunicacao")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Escreva um comando print() com um texto entre aspas para enviar o sinal inicial.",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Primeiro sinal enviado! Energia atual: {energia}.",
            "dicas": [
                "Escreva print seguido de parênteses e um texto entre aspas.",
                "Exemplo de formato: print(\"Canal pronto\")",
            ],
        },
        {
            "titulo": "Confirmar dupla transmissão",
            "objetivo": "Use dois comandos print() para exibir duas linhas de status na tela.",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Cada chamada a print() gera uma linha na saída. Você pode encadear vários comandos print() um após o outro.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "O rádio do setor exige duas confirmações seguidas para manter a frequência aberta.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'print("Linha 1")\nprint("Linha 2")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Escreva dois comandos print() com textos entre aspas para mostrar duas linhas.",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Frequência estabilizada! Energia atual: {energia}.",
            "dicas": [
                "Coloque um print(...) em uma linha e outro print(...) na linha seguinte.",
                "Ambos os textos devem estar entre aspas.",
            ],
        },
    ],
}