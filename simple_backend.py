#!/usr/bin/env python3
"""
🚀 SOPHITREND - Servidor Simples para Teste
Sistema de IA para conectar com o frontend
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
import asyncio
import random
from datetime import datetime
import json

# Cria o app FastAPI
app = FastAPI(title="🚀 SOPHITREND AI", version="1.0.0")

# CORS para permitir conexão com frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dados simulados de sinais de trading
SIGNALS_DATA = {
    "EUR/USD": {
        "symbol": "EUR/USD",
        "signal": "STRONG_BUY",
        "confidence": 92,
        "strength": "HIGH",
        "price": 1.16430,
        "change": -0.21,
        "rsi": 35.2,
        "macd": 0.0015,
        "bollinger": "Lower band touch",
        "news_sentiment": 0.78,
        "volume": "High",
        "timestamp": datetime.now().isoformat()
    },
    "GBP/USD": {
        "symbol": "GBP/USD", 
        "signal": "BUY",
        "confidence": 85,
        "strength": "MEDIUM",
        "price": 1.34210,
        "change": -0.16,
        "rsi": 42.1,
        "macd": 0.0008,
        "bollinger": "Middle band",
        "news_sentiment": 0.65,
        "volume": "Medium",
        "timestamp": datetime.now().isoformat()
    },
    "USD/JPY": {
        "symbol": "USD/JPY",
        "signal": "HOLD",
        "confidence": 70,
        "strength": "LOW",
        "price": 149.85,
        "change": 0.12,
        "rsi": 55.3,
        "macd": -0.0002,
        "bollinger": "Upper band",
        "news_sentiment": 0.45,
        "volume": "Low",
        "timestamp": datetime.now().isoformat()
    }
}

@app.get("/")
async def root():
    """Página inicial"""
    return {
        "message": "🚀 SOPHITREND AI - Sistema de IA Generativa para Forex",
        "status": "online",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/api/health")
async def health_check():
    """Status de saúde do sistema"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "ai_models": True,
        "services": {
            "market_data": True,
            "news_analysis": True,
            "trading_signals": True
        }
    }

@app.get("/api/status")
async def get_status():
    """Status do sistema para o frontend"""
    return {
        "status": "online",
        "message": "Sistema SOPHITREND funcionando perfeitamente!",
        "signals": list(SIGNALS_DATA.values()),
        "timestamp": datetime.now().isoformat()
    }

@app.get("/api/signals")
async def get_signals():
    """Obtém todos os sinais de trading"""
    return {
        "status": "online",
        "signals": list(SIGNALS_DATA.values()),
        "total": len(SIGNALS_DATA),
        "timestamp": datetime.now().isoformat()
    }

@app.get("/api/signals/{symbol}")
async def get_signal(symbol: str):
    """Obtém sinal para um par específico"""
    symbol = symbol.upper()
    if symbol in SIGNALS_DATA:
        return SIGNALS_DATA[symbol]
    return {"error": "Par não encontrado"}

@app.post("/api/analyze")
async def analyze_signal(data: dict):
    """Análise de sinal via IA"""
    symbol = data.get("symbol", "EUR/USD")
    
    # Simula análise da IA
    analysis = {
        "symbol": symbol,
        "ai_analysis": {
            "recommendation": "STRONG_BUY",
            "confidence": random.randint(85, 95),
            "reasoning": "Múltiplas confirmações técnicas indicam tendência de alta forte",
            "risk_level": "MEDIUM",
            "stop_loss": 1.1600,
            "take_profit": 1.1700
        },
        "technical_indicators": {
            "rsi": random.randint(30, 70),
            "macd": round(random.uniform(-0.01, 0.01), 4),
            "bollinger_position": "Lower band"
        },
        "news_sentiment": round(random.uniform(0.6, 0.9), 2),
        "timestamp": datetime.now().isoformat()
    }
    
    return analysis

@app.get("/api/v1/status")
async def get_v1_status():
    """Status para API v1"""
    return {
        "status": "online",
        "ai_system": "active",
        "signals_available": len(SIGNALS_DATA),
        "timestamp": datetime.now().isoformat()
    }

if __name__ == "__main__":
    print("🚀 Iniciando SOPHITREND AI Server...")
    print("📡 Servidor rodando em: http://localhost:8000")
    print("🔗 Frontend deve conectar em: http://localhost:3000")
    print("✅ Sistema pronto para uso!")
    
    uvicorn.run(
        "simple_backend:app",
        host="0.0.0.0",
        port=8000,
        reload=False,
        log_level="info"
    )


