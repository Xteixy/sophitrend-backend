#!/usr/bin/env python3
# 🚀 SOPHITREND - SERVIDOR SIMPLES PARA DEMONSTRAÇÃO
# Sistema de IA Generativa funcionando sem dependências complexas

import asyncio
import json
import random
import time
from datetime import datetime
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn

# Inicializa FastAPI
app = FastAPI(
    title="🚀 SOPHITREND - Servidor de Demonstração",
    description="Sistema de IA Generativa para Trading - Versão Demo",
    version="1.0.0",
)

# Configuração CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modelos de dados
class AnalysisRequest(BaseModel):
    symbol: str
    action: str = "analyze"

class Signal(BaseModel):
    symbol: str
    direction: str
    strength: str
    updateTime: str
    confidence: float

# Simulação de sinais de trading
def generate_signals():
    symbols = ["EUR/USD", "GBP/USD", "USD/JPY", "AUD/USD", "USD/CAD"]
    directions = ["buy", "sell", "hold"]
    strengths = ["strong", "general", "weak"]
    
    signals = []
    for i in range(10):
        signal = Signal(
            symbol=random.choice(symbols),
            direction=random.choice(directions),
            strength=random.choice(strengths),
            updateTime=datetime.now().strftime("%H:%M:%S"),
            confidence=round(random.uniform(0.6, 0.95), 2)
        )
        signals.append(signal)
    
    return signals

# Rotas da API
@app.get("/")
async def root():
    return {
        "message": "🚀 SOPHITREND - Sistema de IA Generativa para Trading",
        "status": "online",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/api/status")
async def get_status():
    return {
        "status": "online",
        "message": "Sistema SOPHITREND funcionando perfeitamente!",
        "signals_count": len(generate_signals()),
        "timestamp": datetime.now().isoformat()
    }

@app.get("/api/signals")
async def get_signals():
    signals = generate_signals()
    return {
        "signals": [signal.dict() for signal in signals],
        "total": len(signals),
        "timestamp": datetime.now().isoformat()
    }

@app.post("/api/analyze")
async def analyze_symbol(request: AnalysisRequest):
    # Simulação de análise da IA
    analysis_result = {
        "symbol": request.symbol,
        "recommendation": random.choice(["buy", "sell", "hold"]),
        "confidence": round(random.uniform(0.7, 0.95), 2),
        "reason": f"Análise da IA Generativa para {request.symbol}",
        "timestamp": datetime.now().isoformat()
    }
    
    return {
        "success": True,
        "analysis": analysis_result
    }

if __name__ == "__main__":
    print("🚀 Iniciando servidor SOPHITREND...")
    print("📍 Endpoint: http://localhost:8000")
    print("📊 API Status: http://localhost:8000/api/status")
    print("📈 Sinais: http://localhost:8000/api/signals")
    print("🔍 Análise: POST http://localhost:8000/api/analyze")
    print("=" * 50)
    
    uvicorn.run(app, host="0.0.0.0", port=8000)
