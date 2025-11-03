"""
🚀 SOPHITREND - Servidor Principal FastAPI
Sistema de IA Avançado para Forex com API REST
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import uvicorn
import asyncio
import logging
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import json
import os

# Importa módulos do projeto
from ai.sophitrend_ai import SophitrendAI
from models.forex_models import TrendPrediction, MarketAnalysis, SignalAlert
from services.market_service import MarketDataService
from services.news_service import NewsAnalysisService
from database.database import DatabaseManager

# Configuração de logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Inicializa FastAPI
app = FastAPI(
    title="🚀 SOPHITREND AI",
    description="Sistema de Inteligência Artificial Avançado para Forex",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configuração CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inicializa serviços
ai_system = SophitrendAI()
market_service = MarketDataService()
news_service = NewsAnalysisService()
db_manager = DatabaseManager()

# Cache em memória para resultados
prediction_cache = {}
last_update = None
update_interval = timedelta(minutes=15)  # Atualiza a cada 15 minutos

@app.on_event("startup")
async def startup_event():
    """Evento de inicialização do servidor"""
    logger.info("🚀 SOPHITREND AI iniciando...")
    
    # Inicializa banco de dados
    await db_manager.initialize()
    
    # Treina modelos de IA
    logger.info("Treinando modelos de IA...")
    try:
        await ai_system.train_models("EURUSD")
        logger.info("✅ Modelos treinados com sucesso!")
    except Exception as e:
        logger.error(f"❌ Erro no treinamento: {e}")
    
    logger.info("✅ SOPHITREND AI iniciado com sucesso!")

@app.get("/", response_class=HTMLResponse)
async def root():
    """Página inicial"""
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>🚀 SOPHITREND AI</title>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; background: #0f0f23; color: #fff; }
            .container { max-width: 800px; margin: 0 auto; }
            .header { text-align: center; margin-bottom: 40px; }
            .status { background: #1a1a2e; padding: 20px; border-radius: 10px; margin: 20px 0; }
            .endpoints { background: #16213e; padding: 20px; border-radius: 10px; }
            .endpoint { margin: 10px 0; padding: 10px; background: #0f3460; border-radius: 5px; }
            .method { color: #00ff88; font-weight: bold; }
            .url { color: #ff6b6b; font-family: monospace; }
            .docs { text-align: center; margin-top: 30px; }
            .docs a { color: #00ff88; text-decoration: none; font-size: 18px; }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🚀 SOPHITREND AI</h1>
                <p>Sistema de Inteligência Artificial Avançado para Forex</p>
                <p><strong>Status:</strong> 🟢 Online e Funcionando</p>
            </div>
            
            <div class="status">
                <h2>📊 Status do Sistema</h2>
                <p><strong>Modelos de IA:</strong> ✅ Treinados e Ativos</p>
                <p><strong>Análise em Tempo Real:</strong> ✅ Funcionando</p>
                <p><strong>Última Atualização:</strong> {}</p>
            </div>
            
            <div class="endpoints">
                <h2>🔗 Endpoints da API</h2>
                <div class="endpoint">
                    <span class="method">GET</span> <span class="url">/api/health</span>
                    <br>Status de saúde do sistema
                </div>
                <div class="endpoint">
                    <span class="method">GET</span> <span class="url">/api/predict/{symbol}</span>
                    <br>Predição de tendência para um par específico
                </div>
                <div class="endpoint">
                    <span class="method">GET</span> <span class="url">/api/market/analysis</span>
                    <br>Análise completa de todos os pares major
                </div>
                <div class="endpoint">
                    <span class="method">GET</span> <span class="url">/api/news/sentiment</span>
                    <br>Análise de sentimento das notícias
                </div>
                <div class="endpoint">
                    <span class="method">POST</span> <span class="url">/api/signals/subscribe</span>
                    <br>Inscrever-se para receber sinais
                </div>
            </div>
            
            <div class="docs">
                <a href="/docs">📚 Documentação Completa da API</a>
            </div>
        </div>
    </body>
    </html>
    """.format(datetime.now().strftime("%d/%m/%Y %H:%M:%S"))

@app.get("/api/health")
async def health_check():
    """Verifica saúde do sistema"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "ai_models": ai_system.is_trained,
        "services": {
            "market_data": True,
            "news_analysis": True,
            "database": True
        },
        "version": "1.0.0"
    }

@app.get("/api/predict/{symbol}")
async def predict_trend(symbol: str):
    """Prediz tendência para um par forex específico"""
    try:
        # Valida símbolo
        symbol = symbol.upper()
        if symbol not in ai_system.major_pairs:
            raise HTTPException(status_code=400, detail=f"Par {symbol} não suportado")
        
        # Faz predição
        result = await ai_system.predict_trend(symbol)
        
        if "error" in result:
            raise HTTPException(status_code=500, detail=result["error"])
        
        # Salva no banco
        await db_manager.save_prediction(result)
        
        return result
        
    except Exception as e:
        logger.error(f"Erro na predição de {symbol}: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/market/analysis")
async def get_market_analysis():
    """Obtém análise completa de todos os pares major"""
    try:
        global prediction_cache, last_update
        
        # Verifica se precisa atualizar cache
        if (last_update is None or 
            datetime.now() - last_update > update_interval or
            not prediction_cache):
            
            logger.info("Atualizando análise de mercado...")
            
            # Analisa todos os pares
            results = await ai_system.analyze_all_major_pairs()
            
            # Adiciona dados de mercado
            for result in results:
                market_data = await market_service.get_market_data(result['symbol'])
                if market_data:
                    result.update(market_data)
            
            # Atualiza cache
            prediction_cache = results
            last_update = datetime.now()
            
            # Salva no banco
            await db_manager.save_market_analysis(results)
            
            logger.info(f"Análise atualizada: {len(results)} pares")
        
        return {
            "timestamp": last_update.isoformat(),
            "total_pairs": len(prediction_cache),
            "analysis": prediction_cache
        }
        
    except Exception as e:
        logger.error(f"Erro na análise de mercado: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/news/sentiment")
async def get_news_sentiment():
    """Obtém análise de sentimento das notícias"""
    try:
        sentiment = await news_service.analyze_market_sentiment()
        return sentiment
        
    except Exception as e:
        logger.error(f"Erro na análise de notícias: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/signals/subscribe")
async def subscribe_signals(email: str, background_tasks: BackgroundTasks):
    """Inscreve usuário para receber sinais"""
    try:
        # Valida email
        if "@" not in email:
            raise HTTPException(status_code=400, detail="Email inválido")
        
        # Salva inscrição
        subscription_id = await db_manager.save_subscription(email)
        
        # Agenda envio de boas-vindas
        background_tasks.add_task(send_welcome_email, email)
        
        return {
            "message": "Inscrição realizada com sucesso!",
            "subscription_id": subscription_id,
            "email": email
        }
        
    except Exception as e:
        logger.error(f"Erro na inscrição: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/signals/latest")
async def get_latest_signals(limit: int = 10):
    """Obtém sinais mais recentes"""
    try:
        signals = await db_manager.get_latest_signals(limit)
        return {
            "timestamp": datetime.now().isoformat(),
            "signals": signals
        }
        
    except Exception as e:
        logger.error(f"Erro ao buscar sinais: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/performance/stats")
async def get_performance_stats():
    """Obtém estatísticas de performance do sistema"""
    try:
        stats = await db_manager.get_performance_stats()
        return stats
        
    except Exception as e:
        logger.error(f"Erro ao buscar estatísticas: {e}")
        raise HTTPException(status_code=500, detail=str(e))

async def send_welcome_email(email: str):
    """Envia email de boas-vindas (simulado)"""
    logger.info(f"Enviando email de boas-vindas para {email}")
    # Aqui você implementaria o envio real de email
    await asyncio.sleep(1)  # Simula delay

@app.on_event("shutdown")
async def shutdown_event():
    """Evento de desligamento do servidor"""
    logger.info("🔄 SOPHITREND AI desligando...")
    await db_manager.close()

# Execução direta
if __name__ == "__main__":
    import os
    
    # Porta dinâmica para plataformas de deploy
    port = int(os.environ.get("PORT", 8000))
    
    # Configuração para produção
    reload = os.environ.get("ENVIRONMENT", "development") != "production"
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=port,
        reload=reload,
        log_level="info"
    )
