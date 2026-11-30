import unittest

from app import create_app


class TestWarehouseWebApp(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()

    def test_create_and_list_multiple_warehouses(self):
        self.client.post(
            "/warehouses", data={"name": "North", "capacity": "20"}
        )
        self.client.post(
            "/warehouses", data={"name": "South", "capacity": "10"}
        )

        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"North", response.data)
        self.assertIn(b"South", response.data)
        self.assertIn(b"20.00", response.data)
        self.assertIn(b"10.00", response.data)

    def test_add_and_remove_stock_from_warehouse(self):
        self.client.post(
            "/warehouses", data={"name": "Main", "capacity": "10"}
        )

        added = self.client.post(
            "/warehouses/1/stock",
            data={"action": "add", "amount": "7"},
            follow_redirects=True,
        )
        self.assertIn(b"7.00", added.data)

        removed = self.client.post(
            "/warehouses/1/stock",
            data={"action": "remove", "amount": "3"},
            follow_redirects=True,
        )
        self.assertIn(b"4.00", removed.data)

    def test_reject_invalid_warehouse_and_stock_values(self):
        response = self.client.post(
            "/warehouses", data={"name": "Invalid", "capacity": "inf"}
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn(b"positive capacity", response.data)

        self.client.post(
            "/warehouses", data={"name": "Main", "capacity": "10"}
        )
        response = self.client.post(
            "/warehouses/1/stock",
            data={"action": "add", "amount": "-1"},
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn(b"positive quantity", response.data)


if __name__ == "__main__":
    unittest.main()
