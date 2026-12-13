import tempfile
import unittest
import zipfile
from pathlib import Path
from transit import load_gtfs, search_routes

class TransitTests(unittest.TestCase):
    def test_static_data_and_direction(self):
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/"fixture.zip"
            with zipfile.ZipFile(path,"w") as z:
                z.writestr("routes.txt","route_id,route_short_name,route_long_name\nr1,123,Linha São Teste\n")
                z.writestr("stops.txt","stop_id,stop_name,stop_lat,stop_lon\ns1,Ponto A,-2.5,-44.3\ns2,Ponto B,-2.6,-44.2\n")
                z.writestr("trips.txt","route_id,trip_id,direction_id,trip_headsign\nr1,t1,0,Centro\nr1,t2,1,Bairro\n")
                z.writestr("stop_times.txt","trip_id,stop_id,stop_sequence\nt1,s2,2\nt1,s1,1\nt2,s2,1\nt2,s1,2\n")
            data=load_gtfs(path)
            self.assertEqual(data["mode"],"static_gtfs")
            self.assertEqual(search_routes(data,"sao")[0]["id"],"r1")
            self.assertEqual(len(data["patterns"]),2)
            self.assertEqual(data["patterns"][0]["stops"],["s1","s2"])
            self.assertEqual(data["patterns"][1]["stops"],["s2","s1"])
    def test_missing_table(self):
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/"empty.zip"
            with zipfile.ZipFile(path,"w"): pass
            with self.assertRaises(KeyError): load_gtfs(path)

if __name__=="__main__":
    unittest.main()
