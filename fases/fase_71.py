# -*- coding: utf-8 -*-
"""Fase 71 — Repetir instruções enquanto uma condição for verdadeira com while."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "carga": 10}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use um laço while para aumentar carga até atingir pelo menos 30 e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "pulsos": 3}


def _ver_m2(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 3:
        return "Use um laço while com contador decrescente até 0 e exiba cada passo com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 71,
    "titulo": "Ciclo Contínuo",
    "conceito_logica": "Controlar repetições com laço while e atualização de variável de controle",
    "boas_vindas_aria": "Fase 71: o while repete enquanto a condição for True — não esqueça de atualizar a variável para não travar!",
    "missoes": [
        {
            "titulo": "Recarregar até atingir 30 com while",
            "objetivo": "Enquanto carga < 30, some carga += 10 e ao final exiba carga com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O laço while executa enquanto a condição for verdadeira; atualizar a variável dentro do bloco faz o laço terminar."]},
                {"titulo": "História e contexto", "paragrafos": ["A célula começa com carga = 10 e precisa chegar a pelo menos 30."]},
                {"titulo": "Exemplo neutro", "exemplo": "nivel = 0\nwhile nivel < 3:\n    nivel += 1\nprint(nivel)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use while carga < 30: para incrementar carga e exiba o resultado com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Carga estabilizada com while! Energia atual: {energia}.",
            "dicas": ["Atualize carga dentro do while para que carga < 30 deixe de ser verdade."],
        },
        {
            "titulo": "Contagem regressiva com while",
            "objetivo": "Use while pulsos > 0: para exibir pulsos com print() e diminuir pulsos -= 1.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Contagens regressivas com while usam -= 1 a cada passo até chegar ao limite da condição."]},
                {"titulo": "História e contexto", "paragrafos": ["Temos pulsos = 3. Emita cada pulso em ordem decrescente."]},
                {"titulo": "Exemplo neutro", "exemplo": "cont = 3\nwhile cont > 0:\n    print(cont)\n    cont -= 1"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use while pulsos > 0: para imprimir e decrementar pulsos."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem regressiva concluída! Energia atual: {energia}.",
            "dicas": ["Use pulsos -= 1 dentro do bloco while para avançar rumo a 0."],
        },
    ],
}