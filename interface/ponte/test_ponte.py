"""Testes da ponte (sem broker e sem API): o mapeamento das mensagens e a gravação no banco local.

    python -m unittest discover -s interface/ponte

Precisa do submódulo (interface/banco) e do Faker, que o banco local do controlador importa.
"""

import json
import tempfile
import unittest
from datetime import UTC, datetime
from pathlib import Path

import ponte
from hub import banco_local, envio

DDL = Path(__file__).resolve().parent.parent / "banco" / "sql" / "controlador_sqlite.sql"
CHEGADA = datetime(2026, 12, 8, 15, 0, 7, 345000, tzinfo=UTC)
TS = 1796742000000          # 2026-12-08T15:00:00Z em ms


def msg(**campos) -> bytes:
    return json.dumps({"v": 1, **campos}).encode()


class TestMapear(unittest.TestCase):
    def test_porta(self):
        item = ponte.mapear("idoso/butanta/quarto101/porta/banheiro", msg(sensor="MC-38", estado="aberta", ts=TS),
                            CHEGADA)
        self.assertEqual(item, ponte.Leitura("butanta", "quarto101", "porta", "banheiro",
                                             datetime(2026, 12, 8, 15, 0, 0, tzinfo=UTC), estado="aberta"))

    def test_presenca_e_temperatura(self):
        presenca = ponte.mapear("idoso/butanta/quarto101/presenca", msg(estado="detectada", ts=TS), CHEGADA)
        self.assertEqual((presenca.tipo, presenca.lugar, presenca.estado), ("presenca", "quarto", "detectada"))
        temperatura = ponte.mapear("idoso/butanta/quarto101/temperatura", msg(valor=22, ts=TS), CHEGADA)
        self.assertEqual((temperatura.tipo, temperatura.lugar, temperatura.valor), ("temperatura", "quarto", 22.0))
        self.assertIsInstance(temperatura.valor, float)

    def test_sem_ts_vale_a_chegada_sem_fracao(self):
        item = ponte.mapear("idoso/butanta/quarto101/presenca", msg(estado="livre"), CHEGADA)
        self.assertEqual(item.ocorrido_em, datetime(2026, 12, 8, 15, 0, 7, tzinfo=UTC))

    def test_queda_da_pulseira(self):
        item = ponte.mapear("idoso/butanta/quarto101/alerta",
                            msg(id="a1b2c3-42", tipo="queda", estado="ativo", origem="pulseira/a1b2c3",
                                detalhe={"a2": 7.88, "prob": 0.97}, ts=TS), CHEGADA)
        self.assertEqual((item.id_origem, item.tipo, item.estado, item.id_pulseira),
                         ("a1b2c3-42", "queda", "ativo", "a1b2c3"))
        self.assertEqual(json.loads(item.detalhe), {"a2": 7.88, "prob": 0.97})
        self.assertEqual(item.instante, datetime(2026, 12, 8, 15, 0, 0, tzinfo=UTC))

    def test_alerta_do_quarto_sem_pulseira_e_detalhe_vazio(self):
        item = ponte.mapear("idoso/butanta/quarto101/alerta",
                            msg(id="inatividade-1796742000", tipo="inatividade", estado="resolvido",
                                origem="presenca", detalhe={}, ts=TS), CHEGADA)
        self.assertIsNone(item.id_pulseira)
        self.assertIsNone(item.detalhe)

    def test_ignoradas(self):
        casos = [
            ("idoso/butanta/quarto101/status", msg(estado="online")),                 # não vai ao banco
            ("idoso/butanta/quarto101/pulseira/a1b2c3", msg(estado="online")),
            ("outra/butanta/quarto101/presenca", msg(estado="livre")),
            ("idoso/Butantã/quarto101/presenca", msg(estado="livre")),                 # a API recusaria o site
            ("idoso/butanta/quarto101/porta/Porta 1", msg(estado="aberta")),
            ("idoso/butanta/quarto101/presenca", b"nao e json"),
            ("idoso/butanta/quarto101/presenca", b"[1, 2]"),
            ("idoso/butanta/quarto101/presenca", msg(estado="talvez")),
            ("idoso/butanta/quarto101/porta/quarto", msg(estado="detectada")),         # estado de outro sensor
            ("idoso/butanta/quarto101/temperatura", msg(valor=True)),
            ("idoso/butanta/quarto101/temperatura", msg(valor="22")),
            ("idoso/butanta/quarto101/temperatura", msg(valor=300)),
            ("idoso/butanta/quarto101/presenca", msg(estado="livre", ts="ontem")),
            ("idoso/butanta/quarto101/presenca", msg(estado="livre", ts=10 ** 30)),
            ("idoso/butanta/quarto101/alerta", msg(tipo="queda", estado="ativo")),     # sem id
            ("idoso/butanta/quarto101/alerta", msg(id="x-1", tipo="incendio", estado="ativo")),
            ("idoso/butanta/quarto101/alerta", msg(id="x-1", tipo="queda", estado="pendente")),
        ]
        for topico, payload in casos:
            with self.subTest(topico=topico, payload=payload):
                with self.assertRaises(ponte.Ignorada):
                    ponte.mapear(topico, payload, CHEGADA)


class TestGravar(unittest.TestCase):
    def setUp(self):
        self.pasta = tempfile.TemporaryDirectory()
        self.quartos = ponte.Quartos(self.pasta.name, DDL)

    def tearDown(self):
        for con in self.quartos.abertos.values():
            con.close()
        self.pasta.cleanup()

    def gravar(self, topico, payload, retida=False, chegada=CHEGADA):
        return ponte.gravar(self.quartos, ponte.mapear(topico, payload, chegada), retida)

    def banco(self, quarto="quarto101"):
        return self.quartos.banco("butanta", quarto)

    def test_leitura_repetida_nao_entra_de_novo(self):
        self.assertTrue(self.gravar("idoso/butanta/quarto101/presenca", msg(estado="detectada", ts=TS)))
        self.assertFalse(self.gravar("idoso/butanta/quarto101/presenca", msg(estado="detectada", ts=TS)))
        self.assertEqual(banco_local.contagem(self.banco())["pendente"], 1)

    def test_retida_sem_ts_reentregue_nao_duplica(self):
        self.assertTrue(self.gravar("idoso/butanta/quarto101/porta/quarto", msg(estado="aberta")))
        depois = datetime(2026, 12, 8, 16, 0, 0, tzinfo=UTC)          # a ponte reconectou uma hora depois
        self.assertFalse(self.gravar("idoso/butanta/quarto101/porta/quarto", msg(estado="aberta"), retida=True,
                                     chegada=depois))
        # mas um novo valor igual ao anterior, ao vivo (não retido), é um evento novo: o sinal de vida de 5 min
        self.assertTrue(self.gravar("idoso/butanta/quarto101/temperatura", msg(valor=22.5, ts=TS)))
        self.assertTrue(self.gravar("idoso/butanta/quarto101/temperatura", msg(valor=22.5, ts=TS + 300000)))

    def test_porta_nova_vira_sensor(self):
        self.assertTrue(self.gravar("idoso/butanta/quarto101/porta/varanda", msg(estado="aberta", ts=TS)))
        pendentes = banco_local.leituras_pendentes(self.banco())
        self.assertEqual([(p["tipo"], p["lugar"], p["estado"]) for p in pendentes], [("porta", "varanda", "aberta")])

    def test_um_banco_por_quarto(self):
        self.gravar("idoso/butanta/quarto101/presenca", msg(estado="livre", ts=TS))
        self.gravar("idoso/butanta/quarto102/presenca", msg(estado="detectada", ts=TS))
        um = banco_local.leituras_pendentes(self.banco("quarto101"))
        dois = banco_local.leituras_pendentes(self.banco("quarto102"))
        self.assertEqual([(p["quarto"], p["estado"]) for p in um], [("quarto101", "livre")])
        self.assertEqual([(p["quarto"], p["estado"]) for p in dois], [("quarto102", "detectada")])
        reaberto = ponte.Quartos(self.pasta.name, DDL)
        reaberto.abrir_existentes()
        self.assertEqual(sorted(reaberto.abertos), [("butanta", "quarto101"), ("butanta", "quarto102")])
        for con in reaberto.abertos.values():
            con.close()

    def test_queda_cancelada_vai_com_o_inicio_do_ativo(self):
        topico = "idoso/butanta/quarto101/alerta"
        self.assertTrue(self.gravar(topico, msg(id="a1b2c3-42", tipo="queda", estado="ativo",
                                                origem="pulseira/a1b2c3", detalhe={"a2": 7.88, "prob": 0.97},
                                                ts=TS)))
        self.assertFalse(self.gravar(topico, msg(id="a1b2c3-42", tipo="queda", estado="ativo",
                                                 origem="pulseira/a1b2c3", ts=TS)))       # QoS 1 repetido
        self.assertTrue(self.gravar(topico, msg(id="a1b2c3-42", tipo="queda", estado="cancelado",
                                                origem="pulseira/a1b2c3", ts=TS + 12000)))
        pendentes = banco_local.alertas_pendentes(self.banco())
        self.assertEqual(len(pendentes), 1)
        comando = envio.comando_alerta("http://api:5000", "chave", pendentes[0])
        self.assertIn("inicio=2026-12-08T15:00:00Z", comando)
        self.assertIn("fim=2026-12-08T15:00:12Z", comando)
        self.assertIn("estado=cancelado", comando)
        self.assertIn("id_pulseira=a1b2c3", comando)
        self.assertIn('detalhe={"a2":7.88,"prob":0.97}', comando)       # o detalhe do ativo fica

    def test_encerramento_sem_o_ativo_entra_com_inicio_igual_ao_fim(self):
        self.assertTrue(self.gravar("idoso/butanta/quarto101/alerta",
                                    msg(id="temperatura-1796741000", tipo="temperatura", estado="resolvido",
                                        origem="temperatura", ts=TS)))
        alerta = banco_local.alertas_pendentes(self.banco())[0]
        self.assertEqual((alerta["inicio"], alerta["fim"]), ("2026-12-08T15:00:00Z", "2026-12-08T15:00:00Z"))


if __name__ == "__main__":
    unittest.main()
