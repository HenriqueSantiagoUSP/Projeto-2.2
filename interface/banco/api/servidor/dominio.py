"""
Valores do domínio que a API confere antes de gravar.

São os mesmos das restrições CHECK de sql/api_postgres.sql e do protocolo do projeto integrativo; o banco recusaria
de qualquer jeito, mas conferir aqui dá uma mensagem de erro clara (docs/api.md).
"""

TIPOS_SENSOR = ("porta", "presenca", "temperatura")

# estados possíveis de cada tipo de sensor que informa estado (a temperatura informa valor)
ESTADOS_POR_TIPO = {
    "porta": ("aberta", "fechada"),
    "presenca": ("detectada", "livre"),
}

# faixa aceita para a temperatura, em °C (a do LM35)
TEMPERATURA_MINIMA = -40.0
TEMPERATURA_MAXIMA = 125.0

TIPOS_ALERTA = ("queda", "ajuda", "saida_noturna", "banheiro_prolongado", "inatividade", "temperatura",
                "pulseira_offline", "bateria_baixa")
ESTADOS_ALERTA = ("ativo", "resolvido", "cancelado")
