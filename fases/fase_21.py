# -*- coding: utf-8 -*-
"""Fase 21 — Transformar e limpar textos com métodos de string."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "alerta": "  setor ativo  "}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use métodos de texto como .strip() ou .upper() na variável alerta e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "comando": "REINICIAR_REDE"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Converta comando com .lower() e exiba o resultado com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 21,
    "titulo": "Limpeza de Sinal",
    "conceito_logica": "Padronizar textos com .strip(), .upper() e .lower()",
    "boas_vindas_aria": "Fase 21: sinais chegam com espaços extras e letras misturadas — vamos padronizar textos.",
    "missoes": [
        {
            "titulo": "Remover espaços e destacar texto",
            "objetivo": "Use .strip() e/ou .upper() na variável alerta e exiba o resultado com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "O método .strip() remove espaços sobrando nas pontas de um texto, e .upper() transforma todas as letras em maiúsculas.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A variável alerta chegou como \"  setor ativo  \" com espaços nas bordas.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'msg = "  sistema ok  "\nprint(msg.strip().upper())',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Limpe os espaços e/ou passe alerta para maiúsculas e exiba com print().",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Texto padronizado! Energia atual: {energia}.",
            "dicas": [
                "Você pode encadear alerta.strip().upper() dentro de print().",
                "Não esqueça os parênteses vazios nos métodos: .strip() e .upper().",
            ],
        },
        {
            "titulo": "Converter comando para minúsculas",
            "objetivo": "Use comando.lower() e exiba o texto em minúsculas com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "O método .lower() converte todas as letras de um texto para minúsculas, útil para comparar entradas sem erro de caixa.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "O terminal recebeu comando = \"REINICIAR_REDE\" em caixa alta e precisa registrá-lo em minúsculas.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'rotulo = "MODO_ECO"\nprint(rotulo.lower())',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use .lower() em comando e imprima o resultado com print().",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Comando normalizado! Energia atual: {energia}.",
            "dicas": [
                "Escreva print(comando.lower()).",
                "Verifique se o nome da variável é comando.",
            ],
        },
    ],
}