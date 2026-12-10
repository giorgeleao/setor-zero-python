# -*- coding: utf-8 -*-
"""Fase 36 - Média Filtrada por Tipo."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para filtrar apenas quando tipo == 'T1'."
    if env.get("soma_t1") != 120 or env.get("qtd_t1") != 2:
        return "Com soma_t1 = 70, qtd_t1 = 1 e valor = 50, soma_t1 deve ir para 120 e qtd_t1 para 2."
    if saida.strip() != "60":
        return "Calcula media = soma_t1 // qtd_t1 (120 // 2 = 60) e exibe media."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para filtrar apenas quando tipo == 'T2'."
    if env.get("soma_t2") != 150 or env.get("qtd_t2") != 3:
        return "Com soma_t2 = 100, qtd_t2 = 2 e valor = 50, soma_t2 deve ir para 150 e qtd_t2 para 3."
    if saida.strip() != "50":
        return "Calcula media = soma_t2 // qtd_t2 (150 // 3 = 50) e exibe media."
    return None


FASE = {
    "numero": 36,
    "titulo": "Médias Seletivas",
    "boas_vindas_aria": "Vamos calcular a média exata de um tipo específico de leitura sem misturar com outros registros.",
    "missoes": [
        {
            "titulo": "Média do Tipo T1",
            "objetivo": 'Com soma_t1 = 70, qtd_t1 = 1, tipo = "T1" e valor = 50: se tipo == "T1" soma valor em soma_t1 e 1 em qtd_t1; calcula media = soma_t1 // qtd_t1 e exibe print(media).',
            "secoes": [
                {
                    "titulo": "Dividindo apenas pela quantidade do grupo",
                    "paragrafos": [
                        "A média do grupo usa o somatório e a quantidade desse mesmo grupo.",
                    ],
                    "exemplo": 's = 30\nq = 1\nif t == "A":\n    s += 30\n    q += 1\nm = s // q\nprint(m)',
                }
            ],
            "inicial": lambda ctx: {
                "energia": ctx["energia"],
                "soma_t1": 70,
                "qtd_t1": 1,
                "tipo": "T1",
                "valor": 50,
            },
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 45,
            "sucesso": "Média do tipo T1 calculada! Energia atual: {energia}.",
            "dicas": [
                'Dentro de if tipo == "T1":, faz soma_t1 += valor e qtd_t1 += 1.',
                "Fora do if, calcula media = soma_t1 // qtd_t1.",
                "Exibe print(media).",
            ],
        },
        {
            "titulo": "Média do Tipo T2",
            "objetivo": 'Com soma_t2 = 100, qtd_t2 = 2, tipo = "T2" e valor = 50: se tipo == "T2" soma valor em soma_t2 e 1 em qtd_t2; calcula media = soma_t2 // qtd_t2 e exibe print(media).',
            "secoes": [
                {
                    "titulo": "Mantendo a consistência dos acumuladores",
                    "paragrafos": [
                        "Confere sempre se a divisão usa as variáveis corretas (soma_t2 e qtd_t2).",
                    ],
                    "exemplo": 's = 40\nq = 2\nif t == "B":\n    s += 20\n    q += 1\nm = s // q\nprint(m)',
                }
            ],
            "inicial": lambda ctx: {
                "energia": ctx["energia"],
                "soma_t2": 100,
                "qtd_t2": 2,
                "tipo": "T2",
                "valor": 50,
            },
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 45,
            "sucesso": "Média do tipo T2 registrada! Energia atual: {energia}.",
            "dicas": [
                'Compara tipo == "T2" no if.',
                "Atualiza soma_t2 += valor e qtd_t2 += 1 dentro do if.",
                "Calcula media = soma_t2 // qtd_t2 e mostra print(media).",
            ],
        },
    ],
}