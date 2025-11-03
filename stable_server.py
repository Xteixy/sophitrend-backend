#!/usr/bin/env python3
# 🚀 SOPHITREND - SERVIDOR ESTÁVEL E ROBUSTO
# Sistema de IA Generativa funcionando 24/7

import asyncio
import os
import sys
import json
import random
import time
import signal
import sys
from datetime import datetime
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
import threading

# Configuração para manter o servidor ativo
def signal_handler(sig, frame):
    print('\n🛑 Servidor SOPHITREND sendo encerrado...')
    sys.exit(0)

signal.signal(signal.SIGINT, signal_handler)

# Força UTF-8 no Windows para evitar UnicodeEncodeError com emojis
os.environ.setdefault("PYTHONIOENCODING", "utf-8")
try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass

# Inicializa FastAPI
app = FastAPI(
    title="🚀 SOPHITREND - Servidor Estável",
    description="Sistema de IA Generativa para Trading - Versão 24/7",
    version="2.0.0",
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

class RiskStatus(BaseModel):
    daily_loss_limit: float
    daily_loss_current: float
    trading_enabled: bool

# Sistema de sinais em tempo real
class SophitrendSignals:
    def __init__(self):
        self.signals = []
        self.last_update = datetime.now()
        self.generate_initial_signals()
    
    def generate_initial_signals(self):
        symbols = ["EUR/USD", "GBP/USD", "USD/JPY", "AUD/USD", "USD/CAD", "NZD/USD", "USD/CHF", "EUR/GBP"]
        directions = ["buy", "sell", "hold"]
        strengths = ["strong", "general", "weak"]
        
        self.signals = []
        for i in range(15):
            signal = Signal(
                symbol=random.choice(symbols),
                direction=random.choice(directions),
                strength=random.choice(strengths),
                updateTime=datetime.now().strftime("%H:%M:%S"),
                confidence=round(random.uniform(0.6, 0.95), 2)
            )
            self.signals.append(signal)
    
    def update_signals(self):
        """Atualiza sinais a cada 30 segundos"""
        for signal in self.signals:
            if random.random() > 0.7:  # 30% chance de mudar
                signal.direction = random.choice(["buy", "sell", "hold"])
                signal.strength = random.choice(["strong", "general", "weak"])
                signal.confidence = round(random.uniform(0.6, 0.95), 2)
            
            signal.updateTime = datetime.now().strftime("%H:%M:%S")
        
        self.last_update = datetime.now()
        print(f"🔄 Sinais atualizados em {self.last_update.strftime('%H:%M:%S')}")

# Instância global do sistema
sophitrend = SophitrendSignals()

# Função para atualizar sinais em background
def update_signals_background():
    """Atualiza sinais em background a cada 30 segundos"""
    while True:
        try:
            sophitrend.update_signals()
            time.sleep(30)
        except Exception as e:
            print(f"❌ Erro na atualização: {e}")
            time.sleep(30)

# Inicia thread de atualização
update_thread = threading.Thread(target=update_signals_background, daemon=True)
update_thread.start()

# Rotas da API
@app.get("/")
async def root():
    return {
        "message": "🚀 SOPHITREND - Sistema de IA Generativa para Trading",
        "status": "online",
        "version": "2.0.0",
        "timestamp": datetime.now().isoformat(),
        "uptime": "24/7 - Servidor Estável"
    }

@app.get("/api/status")
async def get_status():
    return {
        "status": "online",
        "message": "Sistema SOPHITREND funcionando 24/7!",
        "signals_count": len(sophitrend.signals),
        "last_update": sophitrend.last_update.isoformat(),
        "version": "2.0.0",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/api/risk")
async def get_risk_status():
    # Serviço de risco mínimo (mock): limites estáticos e flag global
    status = RiskStatus(
        daily_loss_limit=1000.0,
        daily_loss_current=0.0,
        trading_enabled=True,
    )
    return status.dict()

@app.get("/api/signals")
async def get_signals():
    return {
        "signals": [signal.dict() for signal in sophitrend.signals],
        "total": len(sophitrend.signals),
        "last_update": sophitrend.last_update.isoformat(),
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
        "factors": [
            "Análise técnica avançada",
            "Sentiment analysis de redes sociais",
            "Indicadores macroeconômicos",
            "Padrões de machine learning"
        ],
        "risk_level": random.choice(["Baixo", "Médio", "Alto"]),
        "timestamp": datetime.now().isoformat()
    }

# --- API v1 Aliases (compatibilidade com README/infra) ---

@app.get("/api/v1/status")
async def get_status_v1():
    return await get_status()

@app.get("/api/v1/risk")
async def get_risk_status_v1():
    return await get_risk_status()

@app.get("/api/v1/signals")
async def get_signals_v1():
    return await get_signals()

@app.post("/api/v1/analyze")
async def analyze_symbol_v1(request: AnalysisRequest):
    return await analyze_symbol(request)
    
    return {
        "success": True,
        "analysis": analysis_result
    }

@app.get("/health")
async def health_check():
    """Endpoint de verificação de saúde"""
    return {
        "status": "healthy",
        "service": "SOPHITREND AI Generativa",
        "uptime": "running",
        "signals_active": len(sophitrend.signals),
        "timestamp": datetime.now().isoformat()
    }

if __name__ == "__main__":
    print("🚀 INICIANDO SERVIDOR SOPHITREND ESTÁVEL...")
    print("=" * 60)
    print("✅ Sistema de IA Generativa configurado")
    print("✅ Atualizações automáticas ativadas")
    print("✅ Thread de background iniciada")
    print("✅ Servidor configurado para 24/7")
    print("=" * 60)
    print("🌐 Servidor rodando em: http://localhost:8000")
    print("📊 API Status: http://localhost:8000/api/status")
    print("📈 Sinais: http://localhost:8000/api/signals")
    print("🔍 Análise: POST http://localhost:8000/api/analyze")
    print("💚 Health Check: http://localhost:8000/health")
    print("=" * 60)
    print("🔄 Sinais sendo atualizados automaticamente a cada 30 segundos...")
    print("⏹️  Pressione Ctrl+C para parar o servidor")
    print("=" * 60)
    
    try:
        uvicorn.run(
            app, 
            host="0.0.0.0", 
            port=8000, 
            log_level="info",
            access_log=True
        )
    except KeyboardInterrupt:
        print("\n🛑 Servidor SOPHITREND encerrado pelo usuário")
    except Exception as e:
        print(f"\n❌ Erro no servidor: {e}")
        sys.exit(1)
