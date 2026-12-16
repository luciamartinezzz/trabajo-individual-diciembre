"""Abre una demo en el navegador y calcula las rutas con Python."""

import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
import webbrowser

from rutas_campus import LUGARES, TRAMOS, crear_grafo, dijkstra


class DemoHandler(BaseHTTPRequestHandler):
    def enviar(self, content_type, body):
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def json(self, data):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.enviar("application/json; charset=utf-8", body)

    def do_GET(self):
        url = urlsplit(self.path)
        if url.path == "/":
            html = Path(__file__).with_name("demo_campus.html")
            self.enviar("text/html; charset=utf-8", html.read_bytes())
        elif url.path == "/map":
            self.json({"places": LUGARES, "trips": TRAMOS})
        elif url.path == "/route":
            self.calcular(parse_qs(url.query))
        else:
            self.send_error(404)

    def calcular(self, params):
        origen = params.get("origin", [""])[0]
        destino = params.get("destination", [""])[0]
        sin_escaleras = params.get("stairs", ["0"])[0] == "1"
        indice = params.get("closure", [""])[0]
        if origen not in LUGARES or destino not in LUGARES:
            self.send_error(400, "Origen o destino desconocido")
            return
        cierre = None
        if indice:
            indices = {str(i): {a, b} for i, (a, b, _, _) in enumerate(TRAMOS)}
            if indice not in indices:
                self.send_error(400, "Tramo desconocido")
                return
            cierre = indices[indice]
        camino, minutos = dijkstra(crear_grafo(sin_escaleras, cierre), origen, destino)
        self.json({"path": camino, "minutes": minutos if camino else None})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sin-abrir", action="store_true", help="No abre el navegador automáticamente.")
    args = parser.parse_args()
    with ThreadingHTTPServer(("127.0.0.1", 0), DemoHandler) as server:
        url = f"http://127.0.0.1:{server.server_port}"
        print(f"Demo disponible en {url}. Pulsa Ctrl+C para cerrarla.", flush=True)
        if not args.sin_abrir:
            webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
