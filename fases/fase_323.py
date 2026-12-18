# -*- coding: utf-8 -*-
"""Fase 323 — Dividir comandos com .split() e inspecionar tokens."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "comando": "ROTACIONAR NODO 07"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Divida comando com comando.split() e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "comando": "ROTACIONAR NODO 07"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(comando.split()) com print() para mostrar a quantidade de tokens."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 323,
    "titulo": "Parser de Comando",
    "conceito_logica": "Quebrar strings em tokens com .split() e medir quantidade com len()",
    "boas_vindas_aria": "Fase 323: .split() separa palavras por espaço para facilitar a leitura de comandos.",
    "missoes": [
        {
            "titulo": "Dividir comando em lista de tokens com .split()",
            "objetivo": "Use print(comando.split()) para exibir os tokens.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Sem argumentos, .split() divide a string pelos espaços em branco e devolve uma lista de tokens."]},
                {"titulo": "História e contexto", "paragrafos": ["Separe comando = \"ROTACIONAR NODO 07\" em tokens."]},
                {"titulo": "Exemplo neutro", "exemplo": 'cmd = "ABRIR PORTA 01"\nprint(cmd.split())'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba comando.split() usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Tokens do comando exibidos! Energia atual: {energia}.",
            "dicas": ["Escreva print(comando.split())."],
        },
        {
            "titulo": "Contar quantos tokens existem em comando.split()",
            "objetivo": "Use print(len(comando.split())) para exibir o total de tokens.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre comando.split() informa quantas partes compõem a instrução."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos tokens possui comando."]},
                {"titulo": "Exemplo neutro", "exemplo": 'cmd = "ABRIR PORTA 01"\nprint(len(cmd.split()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(comando.split()) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Quantidade de tokens exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(comando.split()))."],
        },
    ],
}
