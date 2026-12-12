import time
import sys
import os
import sqlite3
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.packet_monitor import PacketMonitor
from src.response_agent import ResponseAgent
from src.network_detector import NetworkDetector

def save_to_db(stats, alert):
    try:
        conn = sqlite3.connect("sentinel.db")
        c = conn.cursor()
        c.execute("CREATE TABLE IF NOT EXISTS alerts (id INTEGER PRIMARY KEY AUTOINCREMENT, timestamp TEXT, score REAL, alert TEXT, source_ip TEXT)")
        c.execute("CREATE TABLE IF NOT EXISTS traffic_log (id INTEGER PRIMARY KEY AUTOINCREMENT, timestamp TEXT, total_packets INTEGER, tcp INTEGER, udp INTEGER, icmp INTEGER)")
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        c.execute("INSERT INTO traffic_log (timestamp, total_packets, tcp, udp, icmp) VALUES (?,?,?,?,?)", (now, stats.get('total_packets', 0), stats.get('tcp', 0), stats.get('udp', 0), stats.get('icmp', 0)))
        if alert:
            c.execute("INSERT INTO alerts (timestamp, score, alert, source_ip) VALUES (?,?,?,?)", (now, 0.9, alert, str(stats.get('top_source', 'Unknown'))))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"DB error: {e}")

def main():
    print("=" * 60)
    print("   SENTINEL AI - REAL-TIME INTRUSION DETECTION SYSTEM")
    print("=" * 60)
    print("[*] Starting PacketMonitor...")

    monitor = PacketMonitor()
    agent = ResponseAgent()
    detector = NetworkDetector()
    monitor.start()

    try:
        while True:
            time.sleep(5)
            stats = monitor.get_stats()
            is_threat, alerts = detector.analyze(stats)
            alert = alerts[0] if alerts else None
            save_to_db(stats, alert)
            if alert:
                agent.respond({"threat": True, "level": "HIGH", "score": 95, "reason": alert}, stats)
            print(f"[{datetime.now().strftime('%H:%M:%S')}] {'ALERT: ' + alert if alert else 'SAFE'} - Total: {stats.get('total_packets', 0)}")
            print(f"[PACKETS] Total: {stats.get('total_packets', 0)} | TCP: {stats.get('tcp', 0)} | UDP: {stats.get('udp', 0)} | ICMP: {stats.get('icmp', 0)} | SYN: {stats.get('syn', 0)} | Dest Ports: {stats.get('dest_ports', 0)} | Top Source: {stats.get('top_source')}")
    except KeyboardInterrupt:
        print("\n[*] Stopping...")
        monitor.stop()
        print("[*] SentinelAI stopped.")

if __name__ == "__main__":
    main()