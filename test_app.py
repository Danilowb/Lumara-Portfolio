import unittest

from fastapi.testclient import TestClient

from app import app


class TestLumara(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_interface_e_documentacao(self):
        self.assertIn("Gerar plano", self.client.get("/").text)
        self.assertEqual(self.client.get("/docs").status_code, 200)

    def test_alterna_estudo_e_revisao(self):
        resposta = self.client.post("/plano", json={"topicos": ["SQL", "Python"], "sessoes": 4, "minutos": 30})
        self.assertEqual(resposta.status_code, 200)
        plano = resposta.json()
        self.assertEqual(plano["total_minutos"], 120)
        self.assertEqual([s["topico"] for s in plano["sessoes"]], ["SQL", "Python", "SQL", "Python"])
        self.assertEqual(plano["sessoes"][2]["atividade"], "Revisão e exercícios")

    def test_rejeita_entrada_invalida(self):
        for pedido in (
            {"topicos": [" "], "sessoes": 3, "minutos": 30},
            {"topicos": ["SQL"], "sessoes": 13, "minutos": 30},
            {"topicos": ["SQL"], "sessoes": 3, "minutos": 10},
        ):
            with self.subTest(pedido=pedido):
                self.assertEqual(self.client.post("/plano", json=pedido).status_code, 422)


if __name__ == "__main__":
    unittest.main()
