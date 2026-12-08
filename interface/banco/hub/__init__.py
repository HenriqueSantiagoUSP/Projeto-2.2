"""
Fila de envio da ponte (interface/ponte): o banco local em SQLite (banco_local) e o envio à API com o HTTPie
(envio), no padrão outbox: cada leitura e cada alerta fica pendente até a API confirmar o recebimento.

Copiado do controlador do trabalho de Fundamentos de Software (origem e o que mudou em ../README.md).
"""
