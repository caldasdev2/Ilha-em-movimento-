"""Read-only local preview for an authorized GTFS ZIP."""
import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
from transit import load_gtfs, search_routes

def serve(data, port):
    class Handler(BaseHTTPRequestHandler):
        def send_content(self, payload, kind, status=200):
            self.send_response(status)
            self.send_header("Content-Type",kind)
            self.send_header("Content-Length",str(len(payload)))
            self.send_header("Cache-Control","no-store")
            self.send_header("X-Content-Type-Options","nosniff")
            self.send_header("Referrer-Policy","no-referrer")
            self.send_header("Content-Security-Policy","default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'; base-uri 'none'; frame-ancestors 'none'")
            self.end_headers()
            self.wfile.write(payload)
        def do_GET(self):
            request = urlsplit(self.path)
            if request.path == "/":
                self.send_content(Path(__file__).with_name("index.html").read_bytes(),"text/html; charset=utf-8")
            elif request.path == "/api/routes":
                q = parse_qs(request.query).get("q",[""])[0][:200]
                self.send_content(json.dumps({"mode":data["mode"],"routes":search_routes(data,q)},ensure_ascii=False).encode(),"application/json; charset=utf-8")
            elif request.path == "/api/patterns":
                route = parse_qs(request.query).get("route",[""])[0]
                patterns = [{**p,"stops":[data["stops"][s] for s in p["stops"]]} for p in data["patterns"] if p["route_id"]==route]
                self.send_content(json.dumps(patterns,ensure_ascii=False).encode(),"application/json; charset=utf-8")
            else:
                self.send_content(b"Not found","text/plain",404)
    with ThreadingHTTPServer(("127.0.0.1",port),Handler) as server:
        print(f"Ilha em Movimento: http://127.0.0.1:{port}")
        server.serve_forever()

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gtfs",required=True,help="Authorized static GTFS ZIP file")
    parser.add_argument("--port",type=int,default=8000)
    args=parser.parse_args()
    serve(load_gtfs(args.gtfs),args.port)
