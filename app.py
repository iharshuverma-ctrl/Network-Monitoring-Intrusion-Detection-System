from flask import Flask, render_template, jsonify, Response
from threading import Thread
import csv
import io

from capture import start_capture
from shared_data import packet_data
from database import get_recent_alerts, get_all_alerts

app = Flask(__name__)


# ==========================
# Home Page
# ==========================

@app.route("/")
def home():

    alerts = get_recent_alerts()

    return render_template(
        "index.html",
        data=packet_data,
        alerts=alerts
    )


# ==========================
# Live Dashboard Data
# ==========================

@app.route("/stats")
def stats():

    return jsonify(packet_data)


# ==========================
# Download CSV Report
# ==========================

@app.route("/download_csv")
def download_csv():

    alerts = get_all_alerts()

    output = io.StringIO()

    writer = csv.writer(output)

    writer.writerow([
        "Source IP",
        "Destination IP",
        "Protocol",
        "Capture Time"
    ])

    for row in alerts:
        writer.writerow(row)

    response = Response(
        output.getvalue(),
        mimetype="text/csv"
    )

    response.headers[
        "Content-Disposition"
    ] = "attachment; filename=alerts_report.csv"

    return response


# ==========================
# Main
# ==========================

if __name__ == "__main__":

    capture_thread = Thread(target=start_capture)

    capture_thread.daemon = True

    capture_thread.start()

    app.run(
        debug=True,
        use_reloader=False
    )