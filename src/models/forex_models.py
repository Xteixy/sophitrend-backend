"""
📊 Modelos de Dados para o Sistema SOPHITREND
Validação e estruturação de dados usando Pydantic
"""

from pydantic import BaseModel, Field, validator
from typing import List, Dict, Optional, Union
from datetime import datetime
from enum import Enum

class TrendDirection(str, Enum):
    """Direções de tendência"""
    UP = "UP"
    DOWN = "DOWN"
    SIDEWAYS = "SIDEWAYS"

class SignalStrength(str, Enum):
    """Força dos sinais"""
    WEAK = "WEAK"
    MODERATE = "MODERATE"
    STRONG = "STRONG"
    VERY_STRONG = "VERY_STRONG"

class TrendPrediction(BaseModel):
    """Modelo para predições de tendência"""
    symbol: str = Field(..., description="Par de moedas (ex: EURUSD)")
    timestamp: datetime = Field(..., description="Timestamp da predição")
    prediction: TrendDirection = Field(..., description="Direção predita")
    confidence: float = Field(..., ge=0, le=100, description="Confiança da predição (%)")
    current_price: float = Field(..., description="Preço atual")
    trend_strength: float = Field(..., description="Força da tendência")
    rsi: Optional[float] = Field(None, description="Índice de Força Relativa")
    macd: Optional[float] = Field(None, description="MACD")
    volume_ratio: Optional[float] = Field(None, description="Razão de volume")
    
    model_predictions: Dict[str, str] = Field(..., description="Predições individuais dos modelos")
    
    @validator('symbol')
    def validate_symbol(cls, v):
        """Valida formato do símbolo"""
        if not v.isalpha() or len(v) != 6:
            raise ValueError('Símbolo deve ter 6 letras (ex: EURUSD)')
        return v.upper()
    
    @validator('confidence')
    def validate_confidence(cls, v):
        """Valida confiança entre 0 e 100"""
        if not 0 <= v <= 100:
            raise ValueError('Confiança deve estar entre 0 e 100')
        return round(v, 2)

class MarketAnalysis(BaseModel):
    """Modelo para análise completa de mercado"""
    timestamp: datetime = Field(..., description="Timestamp da análise")
    total_pairs: int = Field(..., description="Total de pares analisados")
    analysis: List[TrendPrediction] = Field(..., description="Análises individuais")
    
    market_sentiment: Optional[str] = Field(None, description="Sentimento geral do mercado")
    volatility_index: Optional[float] = Field(None, description="Índice de volatilidade")
    risk_level: Optional[str] = Field(None, description="Nível de risco")

class SignalAlert(BaseModel):
    """Modelo para alertas de sinais"""
    id: Optional[str] = Field(None, description="ID único do sinal")
    symbol: str = Field(..., description="Par de moedas")
    signal_type: str = Field(..., description="Tipo de sinal (BUY/SELL/HOLD)")
    strength: SignalStrength = Field(..., description="Força do sinal")
    entry_price: float = Field(..., description="Preço de entrada sugerido")
    stop_loss: Optional[float] = Field(None, description="Stop loss sugerido")
    take_profit: Optional[float] = Field(None, description="Take profit sugerido")
    risk_reward_ratio: Optional[float] = Field(None, description="Risco/Retorno")
    
    timestamp: datetime = Field(..., description="Timestamp do sinal")
    expiry: Optional[datetime] = Field(None, description="Expiração do sinal")
    
    @validator('risk_reward_ratio')
    def validate_risk_reward(cls, v):
        """Valida razão risco/retorno"""
        if v is not None and v <= 0:
            raise ValueError('Razão risco/retorno deve ser positiva')
        return v

class NewsSentiment(BaseModel):
    """Modelo para análise de sentimento das notícias"""
    timestamp: datetime = Field(..., description="Timestamp da análise")
    overall_sentiment: str = Field(..., description="Sentimento geral (POSITIVE/NEGATIVE/NEUTRAL)")
    sentiment_score: float = Field(..., ge=-1, le=1, description="Score de sentimento (-1 a 1)")
    
    currency_impacts: Dict[str, float] = Field(..., description="Impacto por moeda")
    top_news: List[Dict[str, Union[str, float]]] = Field(..., description="Principais notícias")
    
    @validator('sentiment_score')
    def validate_sentiment_score(cls, v):
        """Valida score de sentimento"""
        if not -1 <= v <= 1:
            raise ValueError('Score de sentimento deve estar entre -1 e 1')
        return round(v, 3)

class PerformanceStats(BaseModel):
    """Modelo para estatísticas de performance"""
    total_predictions: int = Field(..., description="Total de predições feitas")
    accuracy_rate: float = Field(..., ge=0, le=100, description="Taxa de acerto (%)")
    profitable_signals: int = Field(..., description="Sinais lucrativos")
    total_signals: int = Field(..., description="Total de sinais")
    
    best_performing_pair: str = Field(..., description="Par com melhor performance")
    worst_performing_pair: str = Field(..., description="Par com pior performance")
    
    average_confidence: float = Field(..., ge=0, le=100, description="Confiança média (%)")
    model_performance: Dict[str, float] = Field(..., description="Performance por modelo")
    
    @validator('accuracy_rate', 'average_confidence')
    def validate_percentage(cls, v):
        """Valida percentuais"""
        if not 0 <= v <= 100:
            raise ValueError('Percentual deve estar entre 0 e 100')
        return round(v, 2)

class Subscription(BaseModel):
    """Modelo para inscrições de usuários"""
    email: str = Field(..., description="Email do usuário")
    subscription_date: datetime = Field(default_factory=datetime.now, description="Data de inscrição")
    is_active: bool = Field(default=True, description="Status da inscrição")
    
    preferences: Optional[Dict[str, Union[str, List[str]]]] = Field(
        None, description="Preferências do usuário"
    )
    
    @validator('email')
    def validate_email(cls, v):
        """Valida formato do email"""
        if '@' not in v or '.' not in v:
            raise ValueError('Email deve ter formato válido')
        return v.lower()

class MarketData(BaseModel):
    """Modelo para dados de mercado em tempo real"""
    symbol: str = Field(..., description="Par de moedas")
    timestamp: datetime = Field(..., description="Timestamp dos dados")
    
    open: float = Field(..., description="Preço de abertura")
    high: float = Field(..., description="Preço mais alto")
    low: float = Field(..., description="Preço mais baixo")
    close: float = Field(..., description="Preço de fechamento")
    volume: Optional[float] = Field(None, description="Volume")
    
    change: float = Field(..., description="Variação do preço")
    change_percent: float = Field(..., description="Variação percentual")
    
    @validator('change_percent')
    def validate_change_percent(cls, v):
        """Valida variação percentual"""
        return round(v, 4)

class TradingSignal(BaseModel):
    """Modelo para sinais de trading completos"""
    signal_id: str = Field(..., description="ID único do sinal")
    symbol: str = Field(..., description="Par de moedas")
    signal_type: str = Field(..., description="Tipo de sinal")
    
    entry_price: float = Field(..., description="Preço de entrada")
    stop_loss: float = Field(..., description="Stop loss")
    take_profit: float = Field(..., description="Take profit")
    
    risk_amount: float = Field(..., description="Quantidade de risco")
    potential_profit: float = Field(..., description="Lucro potencial")
    risk_reward_ratio: float = Field(..., description="Razão risco/retorno")
    
    confidence: float = Field(..., ge=0, le=100, description="Confiança do sinal")
    expiry: datetime = Field(..., description="Expiração do sinal")
    
    analysis_summary: str = Field(..., description="Resumo da análise")
    technical_indicators: Dict[str, float] = Field(..., description="Indicadores técnicos")
    
    @validator('risk_reward_ratio')
    def validate_risk_reward(cls, v):
        """Valida razão risco/retorno"""
        if v <= 0:
            raise ValueError('Razão risco/retorno deve ser positiva')
        return round(v, 2)
