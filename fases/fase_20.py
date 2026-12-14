# -*- coding: utf-8 -*-
"""Fase 20 — Consolidar variáveis, condições e repetições em Python."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "setor": "Setor Zero", "blocos": 3}


def _ver_m1(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 2:
        return "Combine repetição (for) e exibição (print) para gerar mais de uma linha de saída."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "energia_setor": 120, "meta": 100}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use if / else para comparar energia_setor com meta e exiba o status com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 20,
    "titulo": "Reativação do Setor Zero",
    "conceito_logica": "Integrar variáveis, laços for e decisões if/else no mesmo script",
    "boas_vindas_aria": "Fase 20: vamos unir o que aprendemos até aqui para concluir este bloco!",
    "missoes": [
        {
            "titulo": "Inicializar blocos com laço for",
            "objetivo": "Use um laço for com range(blocos) e exiba o progresso com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Você junta variáveis existentes (como setor e blocos) com laços for e mensagens formatadas.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "O Setor Zero precisa inicializar blocos = 3 módulos em sequência.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'zona = "Sul"\nfor i in range(2):\n    print(f"{zona} - passo {i}")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Escreva um laço for com range(blocos) e imprima uma mensagem a cada passo.",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Blocos inicializados! Energia atual: {energia}.",
            "dicas": [
                "Use for i in range(blocos): e indente o print() dentro dele.",
                "A variável blocos já vale 3 no ambiente.",
            ],
        },
        {
            "titulo": "Validar meta energética com if / else",
            "objetivo": "Compare energia_setor com meta usando if / else e mostre o status com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Comparar uma variável de leitura (energia_setor) contra um limite (meta) é a base de sistemas de controle.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "Com energia_setor = 120 e meta = 100, o painel confirma se o setor atingiu a meta mínima.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'atual = 90\nalvo = 100\nif atual >= alvo:\n    print("Meta batida")\nelse:\n    print("Abaixo da meta")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Escreva if energia_setor >= meta: com print(...) e um else: com outro print(...).",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Setor Zero verificado com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Use >= ou > para comparar energia_setor com meta.",
                "Indente os dois comandos print() dentro do if e do else.",
            ],
        },
    ],
}