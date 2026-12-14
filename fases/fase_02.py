# -*- coding: utf-8 -*-
"""Fase 02 — Criar e usar variáveis em Python."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0)}


def _ver_m1(arvore, saida, env, ini):
    novas = {k: v for k, v in env.items() if k not in ini and not k.startswith("_")}
    if not novas:
        return "Crie uma variável usando = (por exemplo: carga = 60) e mostre o valor com print()."
    if not saida.strip():
        return "Exiba o valor da variável criada usando print(nome_da_variavel)."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0)}


def _ver_m2(arvore, saida, env, ini):
    novas = {k: v for k, v in env.items() if k not in ini and not k.startswith("_")}
    if len(novas) < 2:
        return "Crie duas variáveis diferentes com = e exiba os valores com print()."
    if not saida.strip():
        return "Use print() para mostrar os valores guardados nas suas variáveis."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 2,
    "titulo": "Memória do Gerador",
    "conceito_logica": "Guardar números ou textos em variáveis com =",
    "boas_vindas_aria": "Fase 2: vamos guardar dados em variáveis e exibi-los com print().",
    "missoes": [
        {
            "titulo": "Criar e exibir uma variável",
            "objetivo": "Crie uma variável recebendo um valor com = e mostre esse valor com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Você aprende o que é uma variável: um rótulo que guarda um valor na memória para usar depois.",
                        "O sinal = atribui o valor da direita ao nome da esquerda.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "O painel do gerador precisa registrar um valor de referência antes de iniciar a partida.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "potencia = 120\nprint(potencia)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Crie uma variável com = e exiba o valor dela usando print().",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Variável salva na memória! Energia atual: {energia}.",
            "dicas": [
                "Use um nome sem espaços (ex.: tensao = 110) e depois print(tensao).",
                "Sem aspas ao redor do nome da variável dentro de print(), você vê o valor guardado.",
            ],
        },
        {
            "titulo": "Registrar duas variáveis no painel",
            "objetivo": "Crie duas variáveis com = e mostre os valores na tela com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Um programa pode ter várias variáveis ao mesmo tempo, cada uma guardando uma informação diferente.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "Agora o setor precisa registrar dois parâmetros diferentes para o controle local.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "setor_nome = \"Norte\"\ncarga_kw = 90\nprint(setor_nome, carga_kw)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Defina duas variáveis com = e exiba os valores com print().",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Parâmetros registrados! Energia atual: {energia}.",
            "dicas": [
                "Crie uma variável em cada linha usando =.",
                "Chame print() passando as variáveis criadas.",
            ],
        },
    ],
}