from http.server import HTTPServer, BaseHTTPRequestHandler
import random
import urllib.parse
import json
from datetime import datetime, timezone

class TemperatureGenerator(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed_path = urllib.parse.urlparse(self.path)
        query_params = urllib.parse.parse_qs(parsed_path.query)

        location = query_params.get('location', [''])[0].strip()
        sensorID = query_params.get('sensorID', [''])[0].strip()

        if location:
            match location:
                case "Living Room": sensorID = "1"
                case "Bedroom": sensorID = "2"
                case "Kitchen": sensorID = "3"
                case _: sensorID = "0"

        if sensorID:
            match sensorID:
                case "1": location = "Living Room"
                case "2": location = "Bedroom"
                case "3": location = "Kitchen"
                case _: location = "Unknown"

        temperature = round(random.uniform(15, 30), 1)

        response = {
            "value": temperature,
            "unit": "C",
            "timestamp": datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'),
            "location": location,
            "sensor_id": sensorID,
            "status": "Ok",
            "sensor_type": "temperature",
            "description": f"Temperature in {location}"
        }

        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps(response, ensure_ascii=False).encode('utf-8'))

    def do_HEAD(self):
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()

if __name__ == "__main__":
    server = HTTPServer(('0.0.0.0', 8081), TemperatureGenerator)
    print("Started...")
    server.serve_forever()