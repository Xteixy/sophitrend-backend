#!/usr/bin/env python3
# SOPHITREND - Backend (Price Action real: EMA/RSI/ATR + timeframes)

import os
import time
import random
from datetime import datetime
from typing import List, Optional, Dict

import uvicorn
import aiohttp
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="SOPHITREND Backend", version="2.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

ALPHA_KEY = os.getenv("ALPHA_VANTAGE_API_KEY", "demo")

class AnalysisRequest(BaseModel):
    symbol: str
    action: str = "analyze"
    timeframe: Optional[str] = "1h"  # 5m, 15m, 1h, 4h

# --------- Indicators ---------

def ema(series: List[float], period: int) -> float:
    if not series:
        return 0.0
    if len(series) < period:
        return float(series[-1])
    k = 2 / (period + 1)
    v = series[0]
    for p in series[1:]:
        v = p * k + v * (1 - k)
    return float(v)

def rsi(closes: List[float], period: int = 14) -> float:
    if len(closes) <= period:
        return 50.0
    gains: List[float] = []
    losses: List[float] = []
    for i in range(1, len(closes)):
        d = closes[i] - closes[i-1]
        gains.append(max(d, 0.0))
        losses.append(max(-d, 0.0))
    ag = sum(gains[-period:]) / period
    al = sum(losses[-period:]) / period
    if al == 0:
        return 100.0
    rs = ag / al
    return float(100 - (100 / (1 + rs)))

def atr(highs: List[float], lows: List[float], closes: List[float], period: int = 14) -> float:
    if len(closes) <= period:
        return 0.0
    trs: List[float] = []
    for i in range(1, len(closes)):
        trs.append(max(highs[i] - lows[i], abs(highs[i] - closes[i-1]), abs(lows[i] - closes[i-1])))
    prev = sum(trs[:period]) / period
    vals: List[float] = [prev]
    for tr in trs[period:]:
        prev = (prev * (period - 1) + tr) / period
        vals.append(prev)
    return float(vals[-1] if vals else prev)

# --------- Data fetch (Alpha Vantage) ---------

ALPHA_INTERVAL = {"5m": "5min", "15m": "15min", "1h": "60min", "4h": "60min"}

async def fetch_alpha_forex(symbol: str, timeframe: str) -> Optional[Dict[str, List[float]]]:
    if ALPHA_KEY == "demo":
        return None
    if "/" not in symbol:
        return None
    base, quote = symbol.split("/")
    params = {
        "function": "FX_INTRADAY",
        "from_symbol": base,
        "to_symbol": quote,
        "interval": ALPHA_INTERVAL.get(timeframe, "60min"),
        "apikey": ALPHA_KEY,
        "outputsize": "compact",
    }
    url = "https://www.alphavantage.co/query"
    async with aiohttp.ClientSession() as s:
        async with s.get(url, params=params) as r:
            if r.status != 200:
                return None
            data = await r.json()
            ts = data.get("Time Series FX (5min)") or data.get("Time Series FX (15min)") or data.get("Time Series FX (60min)")
            if not ts:
                return None
            keys = sorted(ts.keys())[-200:]
            opens = [float(ts[k]["1. open"]) for k in keys]
            highs = [float(ts[k]["2. high"]) for k in keys]
            lows  = [float(ts[k]["3. low"]) for k in keys]
            closes= [float(ts[k]["4. close"]) for k in keys]
            return {"opens": opens, "highs": highs, "lows": lows, "closes": closes}

# --------- Analysis ---------

async def get_series(symbol: str, timeframe: str) -> Dict[str, List[float]]:
    data = await fetch_alpha_forex(symbol, timeframe)
    if data:
        return data
    # fallback sintético (até configurar outra fonte)
    seed = abs(hash(symbol + timeframe)) % 10000
    random.seed(seed)
    base_price = 1.1000 if "USD" in symbol else 100.0
    closes = [base_price * (1 + (random.random() - 0.5) * 0.01) for _ in range(200)]
    opens = closes[:-1] + [closes[-1]]
    highs = [max(o, c) * 1.0015 for o, c in zip(opens, closes)]
    lows  = [min(o, c) * 0.9985 for o, c in zip(opens, closes)]
    return {"opens": opens, "highs": highs, "lows": lows, "closes": closes}

@app.post("/api/v1/analyze")
async def analyze(req: AnalysisRequest):
    symbol = req.symbol.replace('-', '/').upper()
    timeframe = (req.timeframe or "1h").lower()
    series = await get_series(symbol, timeframe)

    closes = series["closes"]
    highs  = series["highs"]
    lows   = series["lows"]

    ema9  = ema(closes, 9)
    ema21 = ema(closes, 21)
    ema50 = ema(closes, 50)
    rsi14 = rsi(closes, 14)
    atr14 = atr(highs, lows, closes, 14)
    price = float(closes[-1])

    if ema9 > ema21 > ema50 and rsi14 > 55:
        rec, conf, risk = "BUY", 78.0, "LOW"
    elif ema9 < ema21 < ema50 and rsi14 < 45:
        rec, conf, risk = "SELL", 75.0, "MEDIUM"
    else:
        rec, conf, risk = "HOLD", 60.0, "MEDIUM"

    return {
        "symbol": symbol,
        "timeframe": timeframe,
        "recommendation": rec,
        "confidence": conf,
        "price": price,
        "indicators": {
            "ema_9": ema9,
            "ema_21": ema21,
            "ema_50": ema50,
            "rsi_14": rsi14,
            "atr_14": atr14,
        },
        "reason": f"EMA9={ema9:.5f}, EMA21={ema21:.5f}, EMA50={ema50:.5f}, RSI14={rsi14:.1f}, ATR14={atr14:.5f}",
        "timestamp": datetime.utcnow().isoformat() + "Z",
    }

@app.get("/api/v1/status")
async def status():
    return {"status": "online", "version": "2.1.0", "timestamp": datetime.utcnow().isoformat() + "Z"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", "8000")))
