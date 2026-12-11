# -*- coding: utf-8 -*-
"""Fase 17: Caçando o Maior e o Menor Registro — Capítulo 17 da reconstrução."""
import ast


def _tem_for(arvore):
    return any(isinstance(no, ast.For) for no in ast.walk(arvore))


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _eh_numero(val):
    return isinstance(val, (int, float)) and not isinstance(val, bool)


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_for(arvore) or not _tem_if(arvore):
        return "Use 'for' e 'if' para comparar os valores da lista e encontrar o maior."
    if "maior" not in env or not _eh_numero(env["maior"]):
        return "Guarde o maior valor encontrado na variável 'maior'."
    if not saida.strip():
        return "Exiba o valor de 'maior' usando print(maior)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_for(arvore) or not _tem_if(arvore):
        return "Use 'for' e 'if' para encontrar o menor valor da lista."
    if "menor" not in env or not _eh_numero(env["menor"]):
        return "Guarde o menor valor encontrado na variável 'menor'."
    if not saida.strip():
        return "Exiba o valor de 'menor' usando print(menor)."
    return None


FASE = {
    "numero": 17,
    "titulo": "Caçando o Maior e o Menor Registro",
    "boas_vindas_aria": (
        "Capítulo 17 — Picos e Vales da Cidade: Saber onde estão os picos de "
        "demanda e os pontos mais baixos ajuda a proteger a rede contra extremos!"
    ),
    "regras_ast": [
        ["for + if", "Percorra os itens e compare cada um para atualizar o extremo."],
        ["Variáveis maior / menor", "Use 'maior' na 1ª missão e 'menor' na 2ª missão."],
        ["Listas livres", "Crie sua própria lista de números e exiba o resultado."],
    ],
    "missoes": [
        {
            "titulo": "Pico de Carga com maior",
            "objetivo": "Use 'for' e 'if' para achar o maior valor de uma lista, salve em 'maior' e exiba.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 90,
            "sucesso": (
                "Pico de carga identificado! A central agora sabe qual ponto atingiu "
                "o maior valor no lote. Energia atual: {energia}."
            ),
            "dicas": [
                "Crie picos = [40, 95, 60, 80] e comece com maior = picos[0].",
                "Dentro de for p in picos:, use if p > maior: maior = p e depois print(maior).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: O Pico no Transformador",
                    "paragrafos": [
                        "Um transformador registrou várias leituras em sequência e precisamos descobrir qual foi o valor mais alto.",
                        "ARIA explica: 'Começar com o primeiro item da lista evita chutar um número que não exista nos seus dados.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "leituras = [18, 42, 27]\nref = leituras[0]\nfor item in leituras:\n    if item > ref:\n        ref = item\nprint(ref)",
                },
            ],
        },
        {
            "titulo": "Ponto Mais Baixo com menor",
            "objetivo": "Use 'for' e 'if' para achar o menor valor de uma lista, salve em 'menor' e exiba.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 95,
            "sucesso": (
                "Ponto mais baixo localizado! O sistema identificou a leitura mínima "
                "com precisão. Energia atual: {energia}."
            ),
            "dicas": [
                "Crie reservas = [55, 19, 34, 48] e comece com menor = reservas[0].",
                "Use if r < menor: menor = r dentro do laço e exiba com print(menor).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Encontrando o Vale de Reserva",
                    "paragrafos": [
                        "Antes de iniciar um novo ciclo noturno, precisamos saber qual foi o menor nível registrado no grupo.",
                        "ARIA orienta: 'A lógica é espelhada: em vez de buscar > maior, testamos < menor.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "niveis = [35, 12, 28]\nbase_min = niveis[0]\nfor n in niveis:\n    if n < base_min:\n        base_min = n\nprint(base_min)",
                },
            ],
        },
    ],
}