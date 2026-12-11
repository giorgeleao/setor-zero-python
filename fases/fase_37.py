# -*- coding: utf-8 -*-
"""Fase 37: Tratamento de Casos Limite — Capítulo 37 da reconstrução."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _tem_comparacao(arvore):
    return any(isinstance(no, ast.Compare) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore) or not _tem_comparacao(arvore):
        return "Use 'if' com comparação para tratar casos limite (como zero, negativo ou vazio)."
    if not saida.strip():
        return "Exiba o tratamento do caso limite no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Use uma estrutura condicional 'if' para proteger o fluxo contra valores inesperados."
    if not saida.strip():
        return "Exiba a mensagem de validação ou resultado no terminal com print(...)."
    return None


FASE = {
    "numero": 37,
    "titulo": "Tratamento de Casos Limite",
    "boas_vindas_aria": (
        "Capítulo 37 — O Que Acontece Quando o Valor é Zero ou Negativo?: "
        "Na prática, os dados nem sempre vêm bonitinhos. Tratar casos limite "
        "evita que o programa tome decisões erradas!"
    ),
    "regras_ast": [
        ["if + comparação", "Verifique condições de borda (ex.: <= 0, == 0, < 0 ou limite máximo)."],
        ["Resposta clara", "Mostre no terminal como o sistema tratou o caso."],
        ["Cenários livres", "Escolha o caso limite e as mensagens do seu jeito."],
    ],
    "missoes": [
        {
            "titulo": "Interceptando Valor Zero ou Negativo",
            "objetivo": "Crie uma variável numérica e use 'if' com comparação para tratar valor zero, negativo ou fora do padrão.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 180,
            "sucesso": (
                "Caso limite interceptado! O sistema tratou o valor atípico sem "
                "travar a operação. Energia atual: {energia}."
            ),
            "dicas": [
                'Defina carga = 0 (ou -5) e use if carga <= 0: para exibir um aviso de atenção.',
                "Use else: para quando o valor estiver positivo ou normal.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Leitura Zerada no Sensor",
                    "paragrafos": [
                        "Um sensor enviou leitura zero e o sistema precisa reconhecer isso como um caso especial antes de calcular.",
                        "ARIA explica: 'Pensar em zero, negativos e extremos deixa sua lógica muito mais resistente.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'saldo_reserva = 0\nif saldo_reserva <= 0:\n    print("Atenção: reserva zerada ou negativa")\nelse:\n    print("Reserva disponível")',
                },
            ],
        },
        {
            "titulo": "Protegendo o Fluxo Contra Extremos",
            "objetivo": "Use 'if' para validar um valor ou lista/texto antes de prosseguir e exiba no terminal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 185,
            "sucesso": (
                "Proteção ativa! A central bloqueou ou sinalizou o caso atípico "
                "com clareza. Energia atual: {energia}."
            ),
            "dicas": [
                'Teste uma condição como if quantidade == 0: ou if not itens: e exiba sua mensagem.',
                "Mostre o resultado da verificação com print(...).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Fila Vazia ou Sem Dados",
                    "paragrafos": [
                        "Quando não há itens na fila ou o valor está fora do esperado, avisar com clareza evita confusão.",
                        "ARIA diz: 'Bons programas avisam o que aconteceu em vez de deixar tudo silencioso.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'fila_urgente = []\nif len(fila_urgente) == 0:\n    print("Nenhuma urgência na fila no momento")\nelse:\n    print("Existem urgências para atender")',
                },
            ],
        },
    ],
}