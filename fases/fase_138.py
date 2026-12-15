# -*- coding: utf-8 -*-
"""Fase 138 — Acumular valores em um laço while até atingir um teto."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "pacotes": [30, 40, 50, 20], "teto": 80}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use um laço while para somar pacotes sem ultrapassar o teto e exiba o acumulado com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "pacotes": [30, 40, 50, 20], "teto": 80}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Conte quantos pacotes couberam antes de estourar o teto e exiba a contagem com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 138,
    "titulo": "Carga Até o Teto",
    "conceito_logica": "Controlar acumulação com while verificando limite antes de somar",
    "boas_vindas_aria": "Fase 138: checar se o próximo pacote cabe evita estourar a capacidade do canal.",
    "missoes": [
        {
            "titulo": "Somar pacotes enquanto não ultrapassar teto",
            "objetivo": "Use while com índice para somar pacotes enquanto soma + pacotes[i] <= teto e exiba soma com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Testar soma + proximo <= teto antes de somar garante que o acumulado respeite o limite máximo."]},
                {"titulo": "História e contexto", "paragrafos": ["Temos pacotes = [30, 40, 50, 20] e teto = 80. Acumule o máximo que couber sem passar de 80."]},
                {"titulo": "Exemplo neutro", "exemplo": "pesos = [10, 15, 20]\nlim = 25\ntot = 0\ni = 0\nwhile i < len(pesos) and tot + pesos[i] <= lim:\n    tot += pesos[i]\n    i += 1\nprint(tot)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use while para somar pacotes até teto e imprima o total com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Carga acumulada dentro do teto! Energia atual: {energia}.",
            "dicas": ["Verifique i < len(pacotes) e soma + pacotes[i] <= teto na condição do while."],
        },
        {
            "titulo": "Contar quantos pacotes entraram antes do limite",
            "objetivo": "No mesmo processo com while, conte quantos itens foram adicionados e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O próprio contador de passos ou itens adicionados mostra quantos caberam antes do corte."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos pacotes de pacotes couberam sem ultrapassar teto = 80."]},
                {"titulo": "Exemplo neutro", "exemplo": "pesos = [10, 15, 20]\nlim = 25\ntot = 0\ncount = 0\nwhile count < len(pesos) and tot + pesos[count] <= lim:\n    tot += pesos[count]\n    count += 1\nprint(count)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Conte quantos pacotes entraram até o teto e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem de pacotes até o teto concluída! Energia atual: {energia}.",
            "dicas": ["Incremente um contador a cada pacote aceito e imprima com print()."],
        },
    ],
}