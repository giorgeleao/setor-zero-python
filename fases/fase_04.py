# -*- coding: utf-8 -*-
"""Fase 4: Textos Dinâmicos com f-strings — Capítulo 4 da reconstrução."""
import ast


def _tem_fstring(arvore):
    return any(isinstance(no, ast.JoinedStr) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if "operador" not in env or not isinstance(env["operador"], str) or not env["operador"].strip():
        return "Crie a variável 'operador' com um texto não vazio (ex.: operador = 'ARIA')."
    if not _tem_fstring(arvore):
        return 'Use uma f-string (f"...") para montar a mensagem incluindo {operador}.'
    texto_saida = saida.strip()
    if not texto_saida or env["operador"].strip() not in texto_saida:
        return "Exiba uma mensagem usando f-string que inclua o valor da variável 'operador'."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if "setor" not in env or "capacidade" not in env:
        return "Defina as variáveis 'setor' e 'capacidade'."
    if not _tem_fstring(arvore):
        return 'Use uma f-string (f"...") para incluir setor e capacidade na mensagem.'
    texto_saida = saida.strip()
    if not texto_saida or str(env["setor"]) not in texto_saida or str(env["capacidade"]) not in texto_saida:
        return "A mensagem exibida deve conter os valores de 'setor' e 'capacidade' via f-string."
    return None


FASE = {
    "numero": 4,
    "titulo": "Textos Dinâmicos com f-strings",
    "boas_vindas_aria": (
        "Capítulo 4 — Os Telões da Cidade: Os habitantes querem saber quem está "
        "coordenando a reconstrução e qual é a capacidade atual da rede. Vamos usar "
        "f-strings para publicar boletins dinâmicos nos telões!"
    ),
    "regras_ast": [
        ["f-string (f\"...\")", "Obrigatória para inserir variáveis dentro de chaves {variavel}."],
        ["Variáveis exigidas", "Devem existir e aparecer no texto exibido."],
        ["Texto criativo", "Monte a frase do telão do seu jeito."],
    ],
    "missoes": [
        {
            "titulo": "Placa de Boas-Vindas",
            "objetivo": "Crie a variável operador e exiba uma mensagem com f-string incluindo {operador}.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 30,
            "sucesso": (
                "Os alto-falantes e telões da Torre de Controle ganharam voz! Todos os "
                "moradores já veem sua assinatura na rede. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie operador = "ARIA" (ou seu próprio nome de operador) na primeira linha.',
                'Depois use print(f"... {operador} ...") criando a mensagem de boas-vindas.',
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: O Telão da Torre de Controle",
                    "paragrafos": [
                        "A antiga Torre de Controle voltou a receber sinal, mas seu painel principal está em branco.",
                        "ARIA explica: 'Com uma f-string, conseguimos misturar nossas palavras com o valor da variável operador automaticamente.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'piloto = "Leo"\nprint(f"Bem-vindo ao painel, {piloto}!")',
                },
            ],
        },
        {
            "titulo": "Boletim de Capacidade",
            "objetivo": "Crie setor e capacidade e exiba um boletim com f-string contendo ambos os valores.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 35,
            "sucesso": (
                "O Bloco Comercial abriu as portas com letreiros luminosos atualizados em "
                "tempo real! Energia atual: {energia}."
            ),
            "dicas": [
                "Defina setor e capacidade com valores à sua escolha.",
                'Use print(f"... {setor} ... {capacidade} ...") para publicar o boletim.',
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Reabertura do Bloco Comercial",
                    "paragrafos": [
                        "Os comerciantes do Bloco Comercial precisam acompanhar em tempo real o número do setor e a porcentagem de carga antes de religar suas oficinas.",
                        "ARIA pede: 'Coloque as duas variáveis na mesma f-string para transmitir um boletim completo.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'ala = 3\npotencia = 85\nprint(f"Ala {ala} operando em {potencia}%")',
                },
            ],
        },
    ],
}