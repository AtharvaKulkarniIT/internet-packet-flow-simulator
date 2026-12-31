import json
import unittest

from server import app


class ServerTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_serves_built_frontend(self):
        with self.client.get('/') as response:
            self.assertEqual(response.status_code, 200)
            self.assertIn(b'<div id="root"></div>', response.data)

    def test_run_algo_executes_platform_solver(self):
        response = self.client.post(
            '/run-algo',
            json={
                'algo': 'dinic',
                'input': '3 0 2\n0 1 10\n1 2 10\n',
            },
        )

        self.assertEqual(response.status_code, 200)
        result = json.loads(response.get_json()['output'])
        self.assertEqual(result['maxFlow'], 10)


if __name__ == '__main__':
    unittest.main()
