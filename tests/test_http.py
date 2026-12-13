import json
import subprocess
import sys
import tempfile
import time
import unittest
import urllib.request
import urllib.error
import zipfile
import socket
from pathlib import Path

class HttpIntegrationTests(unittest.TestCase):
    def test_local_http_route_search_and_order(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"fixture.zip"
            with zipfile.ZipFile(path,"w") as z:
                z.writestr("routes.txt","route_id,route_short_name,route_long_name\nr,42,Linha São Teste\n")
                z.writestr("stops.txt","stop_id,stop_name,stop_lat,stop_lon\na,Primeira,-2.5,-44.3\nb,Segunda,-2.6,-44.2\n")
                z.writestr("trips.txt","route_id,trip_id,direction_id\nr,t1,0\nr,t2,1\n")
                z.writestr("stop_times.txt","trip_id,stop_id,stop_sequence\nt1,b,2\nt1,a,1\nt2,b,1\nt2,a,2\n")
            with socket.socket() as sock:
                sock.bind(("127.0.0.1",0))
                port=sock.getsockname()[1]
            base=f"http://127.0.0.1:{port}"
            with subprocess.Popen([sys.executable,"server.py","--gtfs",str(path),"--port",str(port)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL) as proc:
                try:
                    for _ in range(50):
                        try:
                            with urllib.request.urlopen(base+"/",timeout=1) as response:
                                self.assertIn("Ilha em Movimento",response.read().decode())
                            break
                        except (OSError,urllib.error.URLError):
                            time.sleep(.1)
                    else:
                        self.fail("Local server did not start")
                    with urllib.request.urlopen(base+"/api/routes?q=sao",timeout=2) as response:
                        data=json.load(response)
                    self.assertEqual(data["mode"],"static_gtfs")
                    self.assertEqual(data["routes"][0]["code"],"42")
                    with urllib.request.urlopen(base+"/api/patterns?route=r",timeout=2) as response:
                        patterns=json.load(response)
                    self.assertEqual([[s["name"] for s in p["stops"]] for p in patterns],[["Primeira","Segunda"],["Segunda","Primeira"]])
                    with self.assertRaises(urllib.error.HTTPError) as e:
                        urllib.request.urlopen(base+"/unknown",timeout=2)
                    self.assertEqual(e.exception.code,404)
                finally:
                    proc.terminate()
                    proc.wait(timeout=5)
