import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer
import json

DB = "sentinel.db"

def get_data():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    try:
        c.execute("SELECT timestamp, score, alert, source_ip FROM alerts ORDER BY id DESC LIMIT 20")
        alerts = c.fetchall()
    except: alerts = []
    try:
        c.execute("SELECT timestamp, total_packets, tcp, udp, icmp FROM traffic_log ORDER BY id DESC LIMIT 20")
        traffic = c.fetchall()
    except: traffic = []
    try:
        c.execute("SELECT COUNT(*) FROM alerts")
        count = c.fetchone()[0]
    except: count = 0
    conn.close()
    return alerts, traffic, count

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        alerts, traffic, count = get_data()
        rows = "".join([f"<tr><td>{a[0][11:19]}</td><td>{a[1]}</td><td>{a[3]}</td><td>{a[2]}</td></tr>" for a in alerts]) or "<tr><td colspan=4>No alerts yet - system is SAFE</td></tr>"
        trows = "".join([f"<tr><td>{t[0][11:19]}</td><td>{t[1]}</td><td>{t[2]}</td><td>{t[3]}</td><td>{t[4]}</td></tr>" for t in traffic]) or "<tr><td colspan=5>No traffic logged yet - run main.py</td></tr>"
        html = f"""<html><head><title>SENTINEL Dashboard</title><meta http-equiv='refresh' content='5'><style>
        body{{font-family:Arial;background:#0f172a;color:white;padding:20px}}
        .card{{background:#1e293b;padding:20px;border-radius:12px;margin-bottom:20px}}
        .big{{font-size:48px;color:#f87171}} table{{width:100%;border-collapse:collapse}} td,th{{padding:8px;border-bottom:1px solid #334155;text-align:left}} th{{color:#94a3b8}}
        .safe{{color:#4ade80}}</style></head><body>
        <h1>🛡️ SENTINEL - Network IDS Dashboard</h1>
        <div class='card'><div>Total Alerts</div><div class='big'>{count}</div><div class='safe'>● Live - auto-refreshes every 5s</div></div>
        <div class='card'><h2>Recent Alerts</h2><table><tr><th>Time</th><th>Score</th><th>Source</th><th>Alert</th></tr>{rows}</table></div>
        <div class='card'><h2>Recent Traffic</h2><table><tr><th>Time</th><th>Total</th><th>TCP</th><th>UDP</th><th>ICMP</th></tr>{trows}</table></div>
        </body></html>"""
        self.send_response(200); self.send_header("Content-type","text/html"); self.end_headers()
        self.wfile.write(html.encode())
    def log_message(self, *a): pass

print("Dashboard at http://localhost:8080 - Press Ctrl+C to stop")
HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()