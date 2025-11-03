"""
🗄️ Gerenciador de Banco de Dados para SOPHITREND
Armazenamento e recuperação de dados de trading e análises
"""

import asyncio
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Union, Any
import json
import sqlite3
import os
from dataclasses import dataclass, asdict
import uuid

logger = logging.getLogger(__name__)

@dataclass
class PredictionRecord:
    """Registro de predição"""
    id: str
    symbol: str
    timestamp: datetime
    prediction: str
    confidence: float
    trend_strength: float
    current_price: float
    model_predictions: Dict[str, str]
    technical_indicators: Dict[str, any]
    analysis_summary: str

@dataclass
class MarketAnalysisRecord:
    """Registro de análise de mercado"""
    id: str
    timestamp: datetime
    total_pairs: int
    analysis_data: List[Dict[str, any]]
    market_sentiment: str
    volatility_index: float
    risk_level: str

@dataclass
class SignalRecord:
    """Registro de sinal de trading"""
    id: str
    symbol: str
    signal_type: str
    strength: str
    entry_price: float
    stop_loss: Optional[float]
    take_profit: Optional[float]
    risk_reward_ratio: Optional[float]
    timestamp: datetime
    expiry: Optional[datetime]
    status: str

@dataclass
class SubscriptionRecord:
    """Registro de inscrição"""
    id: str
    email: str
    created_at: datetime
    is_active: bool
    preferences: Dict[str, any]

class DatabaseManager:
    """
    Gerenciador de banco de dados SQLite para SOPHITREND
    """
    
    def __init__(self, db_path: str = "data/sophitrend.db"):
        self.db_path = db_path
        self.connection: Optional[sqlite3.Connection] = None
        
        # Cria diretório se não existir
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
    
    async def initialize(self):
        """Inicializa o banco de dados e cria tabelas"""
        try:
            logger.info("🗄️ Inicializando banco de dados...")
            
            # Conecta ao banco
            self.connection = sqlite3.connect(self.db_path)
            self.connection.row_factory = sqlite3.Row
            
            # Cria tabelas
            await self._create_tables()
            
            logger.info("✅ Banco de dados inicializado com sucesso!")
            
        except Exception as e:
            logger.error(f"❌ Erro na inicialização do banco: {e}")
            raise
    
    async def _create_tables(self):
        """Cria todas as tabelas necessárias"""
        try:
            cursor = self.connection.cursor()
            
            # Tabela de predições
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS predictions (
                    id TEXT PRIMARY KEY,
                    symbol TEXT NOT NULL,
                    timestamp TEXT NOT NULL,
                    prediction TEXT NOT NULL,
                    confidence REAL NOT NULL,
                    trend_strength REAL NOT NULL,
                    current_price REAL NOT NULL,
                    model_predictions TEXT NOT NULL,
                    technical_indicators TEXT NOT NULL,
                    analysis_summary TEXT NOT NULL,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Tabela de análises de mercado
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS market_analyses (
                    id TEXT PRIMARY KEY,
                    timestamp TEXT NOT NULL,
                    total_pairs INTEGER NOT NULL,
                    analysis_data TEXT NOT NULL,
                    market_sentiment TEXT,
                    volatility_index REAL,
                    risk_level TEXT,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Tabela de sinais
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS signals (
                    id TEXT PRIMARY KEY,
                    symbol TEXT NOT NULL,
                    signal_type TEXT NOT NULL,
                    strength TEXT NOT NULL,
                    entry_price REAL NOT NULL,
                    stop_loss REAL,
                    take_profit REAL,
                    risk_reward_ratio REAL,
                    timestamp TEXT NOT NULL,
                    expiry TEXT,
                    status TEXT DEFAULT 'active',
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Tabela de inscrições
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS subscriptions (
                    id TEXT PRIMARY KEY,
                    email TEXT UNIQUE NOT NULL,
                    created_at TEXT NOT NULL,
                    is_active BOOLEAN DEFAULT 1,
                    preferences TEXT,
                    updated_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Tabela de performance
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS performance_stats (
                    id TEXT PRIMARY KEY,
                    symbol TEXT NOT NULL,
                    total_signals INTEGER DEFAULT 0,
                    successful_signals INTEGER DEFAULT 0,
                    total_profit REAL DEFAULT 0.0,
                    win_rate REAL DEFAULT 0.0,
                    avg_profit REAL DEFAULT 0.0,
                    max_drawdown REAL DEFAULT 0.0,
                    last_updated TEXT DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Índices para performance
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_predictions_symbol ON predictions(symbol)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_predictions_timestamp ON predictions(timestamp)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_signals_symbol ON signals(symbol)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_signals_status ON signals(status)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_signals_timestamp ON signals(timestamp)")
            
            self.connection.commit()
            logger.info("✅ Tabelas criadas com sucesso!")
            
        except Exception as e:
            logger.error(f"❌ Erro na criação das tabelas: {e}")
            raise
    
    async def save_prediction(self, prediction_data: Dict[str, any]) -> str:
        """Salva uma predição no banco"""
        try:
            cursor = self.connection.cursor()
            
            prediction_id = str(uuid.uuid4())
            
            cursor.execute("""
                INSERT INTO predictions (
                    id, symbol, timestamp, prediction, confidence, trend_strength,
                    current_price, model_predictions, technical_indicators, analysis_summary
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                prediction_id,
                prediction_data["symbol"],
                prediction_data["timestamp"],
                prediction_data["prediction"],
                prediction_data["confidence"],
                prediction_data["trend_strength"],
                prediction_data["current_price"],
                json.dumps(prediction_data["model_predictions"]),
                json.dumps(prediction_data["technical_indicators"]),
                prediction_data["analysis_summary"]
            ))
            
            self.connection.commit()
            logger.info(f"✅ Predição salva: {prediction_id}")
            
            return prediction_id
            
        except Exception as e:
            logger.error(f"❌ Erro ao salvar predição: {e}")
            raise
    
    async def save_market_analysis(self, analysis_data: List[Dict[str, any]]) -> str:
        """Salva análise de mercado no banco"""
        try:
            cursor = self.connection.cursor()
            
            analysis_id = str(uuid.uuid4())
            
            # Calcula métricas agregadas
            total_pairs = len(analysis_data)
            avg_confidence = sum(item.get("confidence", 0) for item in analysis_data) / total_pairs
            avg_trend_strength = sum(item.get("trend_strength", 0) for item in analysis_data) / total_pairs
            
            # Determina sentimento geral
            up_predictions = sum(1 for item in analysis_data if item.get("prediction") == "UP")
            down_predictions = sum(1 for item in analysis_data if item.get("prediction") == "DOWN")
            
            if up_predictions > down_predictions:
                market_sentiment = "BULLISH"
            elif down_predictions > up_predictions:
                market_sentiment = "BEARISH"
            else:
                market_sentiment = "NEUTRAL"
            
            # Calcula índice de volatilidade (simulado)
            volatility_index = round(avg_trend_strength * 0.8, 3)
            
            # Determina nível de risco
            if volatility_index > 0.6:
                risk_level = "HIGH"
            elif volatility_index > 0.3:
                risk_level = "MEDIUM"
            else:
                risk_level = "LOW"
            
            cursor.execute("""
                INSERT INTO market_analyses (
                    id, timestamp, total_pairs, analysis_data, market_sentiment,
                    volatility_index, risk_level
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                analysis_id,
                datetime.now().isoformat(),
                total_pairs,
                json.dumps(analysis_data),
                market_sentiment,
                volatility_index,
                risk_level
            ))
            
            self.connection.commit()
            logger.info(f"✅ Análise de mercado salva: {analysis_id}")
            
            return analysis_id
            
        except Exception as e:
            logger.error(f"❌ Erro ao salvar análise de mercado: {e}")
            raise
    
    async def save_subscription(self, email: str) -> str:
        """Salva uma inscrição no banco"""
        try:
            cursor = self.connection.cursor()
            
            subscription_id = str(uuid.uuid4())
            
            cursor.execute("""
                INSERT INTO subscriptions (id, email, created_at, is_active)
                VALUES (?, ?, ?, ?)
            """, (
                subscription_id,
                email,
                datetime.now().isoformat(),
                True
            ))
            
            self.connection.commit()
            logger.info(f"✅ Inscrição salva: {subscription_id}")
            
            return subscription_id
            
        except Exception as e:
            logger.error(f"❌ Erro ao salvar inscrição: {e}")
            raise
    
    async def get_latest_signals(self, limit: int = 10) -> List[Dict[str, any]]:
        """Obtém sinais mais recentes"""
        try:
            cursor = self.connection.cursor()
            
            cursor.execute("""
                SELECT * FROM signals 
                WHERE status = 'active' 
                ORDER BY timestamp DESC 
                LIMIT ?
            """, (limit,))
            
            rows = cursor.fetchall()
            signals = []
            
            for row in rows:
                signal = {
                    "id": row["id"],
                    "symbol": row["symbol"],
                    "signal_type": row["signal_type"],
                    "strength": row["strength"],
                    "entry_price": row["entry_price"],
                    "stop_loss": row["stop_loss"],
                    "take_profit": row["take_profit"],
                    "risk_reward_ratio": row["risk_reward_ratio"],
                    "timestamp": row["timestamp"],
                    "expiry": row["expiry"],
                    "status": row["status"]
                }
                signals.append(signal)
            
            return signals
            
        except Exception as e:
            logger.error(f"❌ Erro ao buscar sinais: {e}")
            return []
    
    async def get_performance_stats(self) -> Dict[str, any]:
        """Obtém estatísticas de performance"""
        try:
            cursor = self.connection.cursor()
            
            # Estatísticas gerais
            cursor.execute("SELECT COUNT(*) as total_predictions FROM predictions")
            total_predictions = cursor.fetchone()["total_predictions"]
            
            cursor.execute("SELECT COUNT(*) as total_signals FROM signals")
            total_signals = cursor.fetchone()["total_signals"]
            
            cursor.execute("SELECT COUNT(*) as active_signals FROM signals WHERE status = 'active'")
            active_signals = cursor.fetchone()["active_signals"]
            
            cursor.execute("SELECT COUNT(*) as total_subscriptions FROM subscriptions WHERE is_active = 1")
            total_subscriptions = cursor.fetchone()["total_subscriptions"]
            
            # Última predição
            cursor.execute("""
                SELECT symbol, prediction, confidence, timestamp 
                FROM predictions 
                ORDER BY timestamp DESC 
                LIMIT 1
            """)
            last_prediction = cursor.fetchone()
            
            # Predições por símbolo
            cursor.execute("""
                SELECT symbol, COUNT(*) as count, AVG(confidence) as avg_confidence
                FROM predictions 
                GROUP BY symbol 
                ORDER BY count DESC
            """)
            predictions_by_symbol = cursor.fetchall()
            
            stats = {
                "total_predictions": total_predictions,
                "total_signals": total_signals,
                "active_signals": active_signals,
                "total_subscriptions": total_subscriptions,
                "last_prediction": {
                    "symbol": last_prediction["symbol"],
                    "prediction": last_prediction["prediction"],
                    "confidence": last_prediction["confidence"],
                    "timestamp": last_prediction["timestamp"]
                } if last_prediction else None,
                "predictions_by_symbol": [
                    {
                        "symbol": row["symbol"],
                        "count": row["count"],
                        "avg_confidence": round(row["avg_confidence"], 2)
                    }
                    for row in predictions_by_symbol
                ],
                "system_health": "healthy",
                "last_updated": datetime.now().isoformat()
            }
            
            return stats
            
        except Exception as e:
            logger.error(f"❌ Erro ao buscar estatísticas: {e}")
            return {"error": str(e)}
    
    async def get_prediction_history(self, symbol: str, limit: int = 50) -> List[Dict[str, any]]:
        """Obtém histórico de predições para um símbolo"""
        try:
            cursor = self.connection.cursor()
            
            cursor.execute("""
                SELECT * FROM predictions 
                WHERE symbol = ? 
                ORDER BY timestamp DESC 
                LIMIT ?
            """, (symbol, limit))
            
            rows = cursor.fetchall()
            predictions = []
            
            for row in rows:
                prediction = {
                    "id": row["id"],
                    "symbol": row["symbol"],
                    "timestamp": row["timestamp"],
                    "prediction": row["prediction"],
                    "confidence": row["confidence"],
                    "trend_strength": row["trend_strength"],
                    "current_price": row["current_price"],
                    "model_predictions": json.loads(row["model_predictions"]),
                    "technical_indicators": json.loads(row["technical_indicators"]),
                    "analysis_summary": row["analysis_summary"]
                }
                predictions.append(prediction)
            
            return predictions
            
        except Exception as e:
            logger.error(f"❌ Erro ao buscar histórico: {e}")
            return []
    
    async def cleanup_old_data(self, days: int = 30):
        """Remove dados antigos do banco"""
        try:
            cursor = self.connection.cursor()
            cutoff_date = (datetime.now() - timedelta(days=days)).isoformat()
            
            # Remove predições antigas
            cursor.execute("DELETE FROM predictions WHERE timestamp < ?", (cutoff_date,))
            deleted_predictions = cursor.rowcount
            
            # Remove análises antigas
            cursor.execute("DELETE FROM market_analyses WHERE timestamp < ?", (cutoff_date,))
            deleted_analyses = cursor.rowcount
            
            # Remove sinais expirados
            cursor.execute("DELETE FROM signals WHERE expiry < ? AND status != 'active'", (cutoff_date,))
            deleted_signals = cursor.rowcount
            
            self.connection.commit()
            
            logger.info(f"🧹 Limpeza concluída: {deleted_predictions} predições, {deleted_analyses} análises, {deleted_signals} sinais removidos")
            
        except Exception as e:
            logger.error(f"❌ Erro na limpeza: {e}")
    
    async def close(self):
        """Fecha conexão com o banco"""
        try:
            if self.connection:
                self.connection.close()
                logger.info("🔒 Conexão com banco fechada")
        except Exception as e:
            logger.error(f"❌ Erro ao fechar banco: {e}")
    
    def __del__(self):
        """Destrutor para garantir fechamento da conexão"""
        if hasattr(self, 'connection') and self.connection:
            self.connection.close()
