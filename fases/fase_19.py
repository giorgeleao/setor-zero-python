# -*- coding: utf-8 -*-
"""Fase 19: Funções com Lógica e Condições — Capítulo 19 da reconstrução."""
import ast


def _tem_funcao_com_if(arvore):
    for no in ast.walk(arvore):
        if isinstance(no, ast.FunctionDef):
            if any(isinstance(sub, ast.If) for sub in ast.walk(no)):
                return True
    return False


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_funcao_com_if(arvore):
        return "Crie uma função com 'def' que contenha um bloco 'if' dentro dela."
    if not saida.strip():
        return "Chame a função e exiba o resultado da verificação usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_funcao_com_if(arvore):
        return "Crie uma função com 'def' e 'if' (e 'return' se quiser devolver um valor)."
    if not saida.strip():
        return "Chame sua função e exiba a saída no terminal com print(...)."
    return None


FASE = {
    "numero": 19,
    "titulo": "Funções com Lógica e Condições",
    "boas_vindas_aria": (
        "Capítulo 19 — Regras Encapsuladas: Agora que você já sabe criar funções "
        "e tomar decisões com 'if', vamos colocar condições dentro de funções "
        "para avaliar regras da cidade!"
    ),
    "regras_ast": [
        ["def + if", "A estrutura condicional if deve ficar dentro da definição da função."],
        ["Execução real", "Chame a função no código para que a lógica seja testada."],
        ["Criação livre", "Escolha os nomes, condições e mensagens da sua função."],
    ],
    "missoes": [
        {
            "titulo": "Função Avaliadora de Alerta",
            "objetivo": "Crie uma função com 'def' e 'if' dentro dela, chame a função e exiba a saída.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 100,
            "sucesso": (
                "Função avaliadora ativa! A central agora executa sua regra "
                "condicional sempre que a função é chamada. Energia atual: {energia}."
            ),
            "dicas": [
                "Escreva def avaliar_alerta(): com um if dentro e um print(...) indentado.",
                "Chame avaliar_alerta() fora da função para rodar o bloco.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Padronizando a Checagem de Risco",
                    "paragrafos": [
                        "Em vez de repetir o mesmo if em vários lugares do código, podemos reunir a regra dentro de uma função.",
                        "ARIA explica: 'Colocar if dentro de def deixa a regra centralizada e fácil de manter.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'def verificar_pressao():\n    p = 90\n    if p > 80:\n        print("Válvula de alívio aberta")\n    else:\n        print("Pressão normal")\n\nverificar_pressao()',
                },
            ],
        },
        {
            "titulo": "Função de Classificação do Setor",
            "objetivo": "Crie uma função com 'def' e 'if' para classificar uma condição e exiba o resultado.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 105,
            "sucesso": (
                "Classificação concluída! Sua função analisou a condição e "
                "respondeu com clareza. Energia atual: {energia}."
            ),
            "dicas": [
                "Crie uma função como def classificar_carga(): com if/else e print(...) (ou return).",
                "Não esqueça de chamar a função e exibir o resultado com print(...).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Diagnóstico Automático de Módulos",
                    "paragrafos": [
                        "Os módulos da cidade precisam de uma função de diagnóstico que avalie o cenário e informe o estado.",
                        "ARIA elogia: 'Você está combinando blocos fundamentais como um desenvolvedor de verdade.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'def estado_bateria():\n    pct = 45\n    if pct >= 50:\n        return "Estável"\n    return "Recarga necessária"\n\nprint(estado_bateria())',
                },
            ],
        },
    ],
}