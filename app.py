from flask import Flask, render_template, jsonify
from teamlead.pw.ecoflow.api import EcoflowApi
import os

# --- ASETUKSET ---
ECOFLOW_ACCESS_KEY = os.environ.get("ECOFLOW_ACCESS_KEY", "OMA_ACCESS_KEY")
ECOFLOW_SECRET_KEY = os.environ.get("ECOFLOW_SECRET_KEY", "OMA_SECRET_KEY")
DELTA_PRO_SERIAL_NUMBER = os.environ.get("ECOFLOW_SN", "OMA_LAITTEEN_SARJANUMERO")

app = Flask(__name__)

def fetch_ecoflow_data():
    """Hakee laajan datan ja palauttaa sen sanakirjana."""
    try:
        api = EcoflowApi(access_key=ECOFLOW_ACCESS_KEY, secret_key=ECOFLOW_SECRET_KEY)
        quota_response = api.get_device_quota_all(DELTA_PRO_SERIAL_NUMBER)
        params = quota_response.json().get('data', {})
        
        data = {
            "soc": params.get('pd.soc'),
            "remainTime": params.get('pd.remainTime', 0),
            "batteryTemp": params.get('bmsMaster.temp', 0),
            "batteryCycles": params.get('bmsMaster.cycles', 0),
            "totalInPower": params.get('pd.wattsInSum', 0),
            "totalOutPower": params.get('pd.wattsOutSum', 0),
            "acOutPower": params.get('inv.outputWatts', 0),
            "dcOutPower": params.get('pd.carWatts', 0) + params.get('pd.usb1Watts', 0) + params.get('pd.usb2Watts', 0) + params.get('pd.typec1Watts', 0) + params.get('pd.typec2Watts', 0),
            "solarInPower": params.get('mppt.inWatts', 0) / 10.0,
            "solarVoltage": params.get('mppt.inVol', 0) / 10.0,
            "solarCurrent": params.get('mppt.inAmp', 0) / 100.0,
            "inverterTemp": params.get('inv.outTemp', 0),
            "fanState": "Päällä" if params.get('inv.fanState', 0) > 0 else "Pois päältä"
        }
        return data
    except Exception as e:
        print(f"Virhe datan haussa: {e}")
        return None

@app.route('/')
def index():
    """Näyttää pääsivun (index.html)."""
    return render_template('index.html')

@app.route('/api/data')
def get_data():
    """Tarjoaa datan JSON-muodossa, jota web-sivu voi kutsua."""
    data = fetch_ecoflow_data()
    if data:
        return jsonify(data)
    else:
        return jsonify({"error": "Datan haku epäonnistui"}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)