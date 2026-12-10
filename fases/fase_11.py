# -*- coding: utf-8 -*-
"""Fase 11 - Faixas e Intervalos."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if e else para testar se a leitura está entre 10 e 50."
    if saida.strip() != "DENTRO DA FAIXA":
        return "Para leitura = 24, a saída esperada é DENTRO DA FAIXA."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if e else para verificar se pressao está fora da faixa segura (abaixo de 20 ou acima de 80)."
    if saida.strip() != "FORA DA FAIXA":
        return "Para pressao = 92, a saída esperada é FORA DA FAIXA."
    return None


FASE = {
    "numero": 11,
    "titulo": "Faixas Operacionais",
    "boas_vindas_aria": "Agora que o ciclo inicial está fechado, vamos testar intervalos e faixas de leitura no sistema.",
    "missoes": [
        {
            "titulo": "Janela Estável",
            "objetivo": 'Com leitura = 24, se leitura >= 10 and leitura <= 50 exibe "DENTRO DA FAIXA", senão exibe "FORA DA FAIXA".',
            "secoes": [
                {
                    "titulo": "Testando um intervalo",
                    "paragrafos": [
                        "Para saber se um valor está dentro de uma faixa, combinamos o limite inferior e o limite superior com and.",
                    ],
                    "exemplo": 'valor = 15\nif valor >= 10 and valor <= 20:\n    print("OK")',
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "leitura": 24},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 30,
            "sucesso": "Leitura dentro da janela segura! Energia atual: {energia}.",
            "dicas": [
                "Escreve if leitura >= 10 and leitura <= 50: com dois-pontos.",
                'Dentro do if, exibe "DENTRO DA FAIXA"; no else, exibe "FORA DA FAIXA".',
                "Confere a escrita exata da mensagem em maiúsculas.",
            ],
        },
        {
            "titulo": "Alerta de Pressão",
            "objetivo": 'Com pressao = 92, se pressao < 20 or pressao > 80 exibe "FORA DA FAIXA", senão exibe "DENTRO DA FAIXA".',
            "secoes": [
                {
                    "titulo": "Quando usar or",
                    "paragrafos": [
                        "or (ou) é útil quando qualquer uma das condições fora do padrão já exige atenção.",
                    ],
                    "exemplo": 'carga = 5\nif carga < 10 or carga > 90:\n    print("ALERTA")',
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "pressao": 92},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 30,
            "sucesso": "Pressão monitorada com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Combina as duas condições com or: if pressao < 20 or pressao > 80:",
                'Exibe "FORA DA FAIXA" quando a condição for verdadeira.',
                "Verifica a indentação de 4 espaços em cada bloco.",
            ],
        },
    ],
}