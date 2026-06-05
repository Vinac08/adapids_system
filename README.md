# ADAPIDS Controlled Learning Lab - Avalanche + PyTorch Version

This is a controlled research prototype for an adaptive Intrusion Detection System using synthetic streaming traffic, PyTorch, replay memory, and optional Avalanche continual learning.

## Features
- Flask dashboard
- Synthetic streaming dataset generator
- Simulated normal traffic and attack scenarios
- Real lightweight PyTorch neural network classifier
- Avalanche Replay strategy when `avalanche-lib` is installed and compatible
- Automatic PyTorch replay fallback if Avalanche is unavailable or fails to initialize
- Incremental learning update using new samples + replay memory
- Static IDS vs adaptive IDS comparison
- Drift score, forgetting rate, retention, and novel attack recall

## Install
```bash
pip install -r requirements.txt
```

If Avalanche installation is heavy or fails on your computer, use:
```bash
pip install Flask==3.0.3 numpy==1.26.4 torch
```
The app will still run with the PyTorch replay fallback.

## Run
```bash
python app.py
```

Open:
```text
http://127.0.0.1:5000
```

## Demo flow
1. Click **Start Lab**.
2. Choose **Mixed Attack Wave** or **Unknown / Zero-Day**.
3. Wait until the drift score increases.
4. Click **Incremental Learning Update**.
5. Show that the adaptive model improves while the static baseline degrades.

## Honest description
This is not a production IDS. It is a safe controlled prototype showing how continual learning can adapt an IDS to evolving attack behavior without retraining from zero. It uses synthetic streaming data rather than live packet capture.
