# -*- coding: utf-8 -*-
"""Fase 33 - Repetição com Sentinela de Parada."""
import ast


def _tem_while(arvore):
    return any(isinstance(no, ast.While) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_while(arvore):
        return "Usa while para repetir enquanto valor != -1."
    if env.get("soma") != 35 or env.get("qtd") != 2:
        return "As leituras válidas antes de -1 somam 35 em 2 itens (soma = 35, qtd = 2)."
    if saida.strip() != "35 2":
        return "Exibe soma e qtd com print(soma, qtd)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_while(arvore):
        return "Usa while para ler até encontrar -1."
    if env.get("total") != 50:
        return "Com leituras [20, 30, -1], o total válido antes de -1 deve ser 50."
    if saida.strip() != "50":
        return "Exibe total com print(total)."
    return None


FASE = {
    "numero": 33,
    "titulo": "Parada por Sentinela",
    "boas_vindas_aria": "Muitos sensores enviam uma sequência de números e usam -1 para avisar que terminaram.",
    "missoes": [
        {
            "titulo": "Soma e Contagem até -1",
            "objetivo": "Com soma = 0, qtd = 0 e a fila simulada leituras = [15, 20, -1] (usa proxima_leitura() para pegar o próximo item), soma os valores diferentes de -1, conta quantos são e exibe print(soma, qtd).",
            "secoes": [
                {
                    "titulo": "Laço enquanto diferente de -1",
                    "paragrafos": [
                        "Enquanto o valor lido for diferente de -1 (!= -1), adicionamos ao total e aumentamos o contador.",
                        "Aqui, proxima_leitura() devolve o próximo número da sequência até chegar em -1.",
                    ],
                    "exemplo": "tot = 0\nval = proxima_leitura()\nwhile val != -1:\n    tot += val\n    val = proxima_leitura()",
                }
            ],
            "inicial": lambda ctx: {
                "energia": ctx["energia"],
                "soma": 0,
                "qtd": 0,
                "_fila": [15, 20, -1],
                "proxima_leitura": lambda _s={"i": 0, "f": [15, 20, -1]}: (
                    _s["f"][_s["i"]]
                    if _s["i"] < len(_s["f"]) and not _s.update({"i": _s["i"] + 1})
                    else -1
                ),
            },
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 40,
            "sucesso": "Leitura encerrada corretamente no -1! Energia atual: {energia}.",
            "dicas": [
                "Chama valor = proxima_leitura() antes do while e também no final de cada volta dentro do while.",
                "Dentro do while valor != -1:, faz soma += valor e qtd += 1.",
                "Fora do while, exibe print(soma, qtd).",
            ],
        },
        {
            "titulo": "Total até o Sinal de Fim",
            "objetivo": "Com total = 0 e proxima_leitura() fornecendo [20, 30, -1], acumula os valores diferentes de -1 em total e exibe print(total).",
            "secoes": [
                {
                    "titulo": "Atualizando a leitura a cada volta",
                    "paragrafos": [
                        "Se não pedirmos a próxima leitura dentro do while, o laço repete o mesmo valor.",
                    ],
                    "exemplo": "s = 0\nx = proxima_leitura()\nwhile x != -1:\n    s += x\n    x = proxima_leitura()\nprint(s)",
                }
            ],
            "inicial": lambda ctx: {
                "energia": ctx["energia"],
                "total": 0,
                "proxima_leitura": lambda _s={"i": 0, "f": [20, 30, -1]}: (
                    _s["f"][_s["i"]]
                    if _s["i"] < len(_s["f"]) and not _s.update({"i": _s["i"] + 1})
                    else -1
                ),
            },
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 40,
            "sucesso": "Total acumulado até a parada! Energia atual: {energia}.",
            "dicas": [
                "Lê valor = proxima_leitura() antes do while valor != -1:.",
                "Dentro do while, soma total += valor e lê valor = proxima_leitura().",
                "Fora do while, exibe print(total).",
            ],
        },
    ],
}