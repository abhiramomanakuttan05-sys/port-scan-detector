# SentinelAI - AI Intrusion Detection System
For educational use only, test only on your own network 

An AI-powered Network Intrusion Detection System that monitors live system traffic, detects anomalies using Machine Learning, and automatically responds to threats.

## Features
- Real-time monitoring of CPU, Memory, Network Speed, Connections
- Anomaly Detection using Isolation Forest (Unsupervised ML)
- Auto Response Agent - Logs alerts to `logs/alerts.log`
- Modular Design: Monitor / Detector / Response

## Tech Stack
- Python, psutil, scikit-learn, joblib, numpy

## How to Run
```bash
pip install -r requirements.txt
python main.py
