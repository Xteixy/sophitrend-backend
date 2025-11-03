"""
📰 Serviço de Análise de Notícias para SOPHITREND
Análise de sentimento e impacto de notícias no mercado Forex
"""

import asyncio
import aiohttp
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Union
import json
import re
from dataclasses import dataclass
import numpy as np

logger = logging.getLogger(__name__)

@dataclass
class NewsItem:
    """Estrutura para item de notícia"""
    title: str
    content: str
    source: str
    published_at: datetime
    url: str
    sentiment_score: float
    sentiment_label: str
    currency_impact: Dict[str, float]
    relevance_score: float

class NewsAnalysisService:
    """
    Serviço para análise de sentimento de notícias relacionadas ao Forex
    """
    
    def __init__(self):
        self.session: Optional[aiohttp.ClientSession] = None
        self.cache = {}
        self.cache_ttl = 300  # 5 minutos
        
        # Palavras-chave para Forex
        self.forex_keywords = [
            "forex", "currency", "exchange rate", "dollar", "euro", "pound", "yen",
            "federal reserve", "ecb", "boe", "boj", "interest rate", "inflation",
            "gdp", "employment", "trade balance", "central bank"
        ]
        
        # Moedas e seus sinônimos
        self.currency_mapping = {
            "USD": ["dollar", "usd", "greenback", "buck", "federal reserve", "fed"],
            "EUR": ["euro", "eur", "ecb", "european central bank"],
            "GBP": ["pound", "gbp", "sterling", "boe", "bank of england"],
            "JPY": ["yen", "jpy", "boj", "bank of japan"],
            "CHF": ["franc", "chf", "swiss franc", "snb"],
            "AUD": ["australian dollar", "aud", "aussie", "rba"],
            "CAD": ["canadian dollar", "cad", "loonie", "boc"],
            "NZD": ["new zealand dollar", "nzd", "kiwi", "rbnz"]
        }
        
        # Fontes de notícias confiáveis
        self.news_sources = [
            "reuters.com", "bloomberg.com", "cnbc.com", "marketwatch.com",
            "investing.com", "fxstreet.com", "forexfactory.com"
        ]
    
    async def __aenter__(self):
        """Context manager entry"""
        self.session = aiohttp.ClientSession(
            timeout=aiohttp.ClientTimeout(total=30),
            headers={
                "User-Agent": "SOPHITREND-AI/1.0"
            }
        )
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        if self.session:
            await self.session.close()
    
    async def initialize(self):
        """Inicializa o serviço"""
        if not self.session:
            self.session = aiohttp.ClientSession(
                timeout=aiohttp.ClientTimeout(total=30),
                headers={
                    "User-Agent": "SOPHITREND-AI/1.0"
                }
            )
    
    async def analyze_market_sentiment(self) -> Dict[str, any]:
        """
        Analisa sentimento geral do mercado baseado em notícias
        """
        try:
            logger.info("📰 Analisando sentimento do mercado...")
            
            # Obtém notícias recentes
            news_items = await self._fetch_recent_news()
            
            if not news_items:
                logger.warning("Nenhuma notícia encontrada")
                return self._get_default_sentiment()
            
            # Analisa sentimento de cada notícia
            analyzed_news = []
            total_sentiment = 0
            currency_impacts = {currency: 0.0 for currency in self.currency_mapping.keys()}
            
            for news in news_items:
                # Analisa sentimento da notícia
                sentiment = await self._analyze_news_sentiment(news)
                news.sentiment_score = sentiment["score"]
                news.sentiment_label = sentiment["label"]
                news.currency_impact = sentiment["currency_impact"]
                news.relevance_score = sentiment["relevance"]
                
                # Acumula impactos
                total_sentiment += sentiment["score"]
                for currency, impact in sentiment["currency_impact"].items():
                    currency_impacts[currency] += impact
                
                analyzed_news.append(news)
            
            # Calcula sentimento geral
            avg_sentiment = total_sentiment / len(analyzed_news) if analyzed_news else 0
            
            # Normaliza impactos por moeda
            for currency in currency_impacts:
                currency_impacts[currency] = round(currency_impacts[currency] / len(analyzed_news), 3)
            
            # Seleciona notícias mais relevantes
            top_news = sorted(analyzed_news, key=lambda x: x.relevance_score, reverse=True)[:5]
            
            result = {
                "timestamp": datetime.now().isoformat(),
                "overall_sentiment": self._get_sentiment_label(avg_sentiment),
                "sentiment_score": round(avg_sentiment, 3),
                "currency_impacts": currency_impacts,
                "total_news_analyzed": len(analyzed_news),
                "top_news": [
                    {
                        "title": news.title,
                        "source": news.source,
                        "sentiment": news.sentiment_label,
                        "sentiment_score": news.sentiment_score,
                        "relevance": news.relevance_score,
                        "currency_impact": news.currency_impact
                    }
                    for news in top_news
                ],
                "market_mood": self._get_market_mood(avg_sentiment),
                "trading_recommendations": self._generate_trading_recommendations(avg_sentiment, currency_impacts)
            }
            
            logger.info(f"✅ Análise de sentimento concluída: {result['overall_sentiment']} ({avg_sentiment:.3f})")
            
            return result
            
        except Exception as e:
            logger.error(f"❌ Erro na análise de sentimento: {e}")
            return self._get_default_sentiment()
    
    async def _fetch_recent_news(self) -> List[NewsItem]:
        """
        Busca notícias recentes relacionadas ao Forex
        """
        try:
            # Em produção, isso viria de APIs reais de notícias
            # Aqui simulamos com notícias fictícias
            simulated_news = [
                NewsItem(
                    title="Federal Reserve mantém taxas de juros estáveis",
                    content="O Federal Reserve decidiu manter as taxas de juros em 5.25-5.50%, indicando cautela sobre inflação persistente.",
                    source="reuters.com",
                    published_at=datetime.now() - timedelta(hours=2),
                    url="https://reuters.com/fed-rates",
                    sentiment_score=0.0,
                    sentiment_label="",
                    currency_impact={},
                    relevance_score=0.0
                ),
                NewsItem(
                    title="ECB sinaliza possível corte de juros em junho",
                    content="O Banco Central Europeu indicou que pode reduzir as taxas de juros em junho se a inflação continuar caindo.",
                    source="bloomberg.com",
                    published_at=datetime.now() - timedelta(hours=4),
                    url="https://bloomberg.com/ecb-rates",
                    sentiment_score=0.0,
                    sentiment_label="",
                    currency_impact={},
                    relevance_score=0.0
                ),
                NewsItem(
                    title="Dados de emprego dos EUA superam expectativas",
                    content="O relatório de emprego não-agrícola mostrou criação de 303 mil postos, acima dos 200 mil esperados.",
                    source="cnbc.com",
                    published_at=datetime.now() - timedelta(hours=6),
                    url="https://cnbc.com/us-jobs",
                    sentiment_score=0.0,
                    sentiment_label="",
                    currency_impact={},
                    relevance_score=0.0
                ),
                NewsItem(
                    title="Incerteza política na Europa afeta Euro",
                    content="Tensões políticas na França e Alemanha criam volatilidade no mercado de câmbio europeu.",
                    source="fxstreet.com",
                    published_at=datetime.now() - timedelta(hours=8),
                    url="https://fxstreet.com/euro-politics",
                    sentiment_score=0.0,
                    sentiment_label="",
                    currency_impact={},
                    relevance_score=0.0
                ),
                NewsItem(
                    title="Banco do Japão mantém política monetária ultra-expansiva",
                    content="O BoJ reafirmou seu compromisso com taxas de juros próximas de zero e compras de títulos.",
                    source="marketwatch.com",
                    published_at=datetime.now() - timedelta(hours=10),
                    url="https://marketwatch.com/boj-policy",
                    sentiment_score=0.0,
                    sentiment_label="",
                    currency_impact={},
                    relevance_score=0.0
                )
            ]
            
            return simulated_news
            
        except Exception as e:
            logger.error(f"❌ Erro ao buscar notícias: {e}")
            return []
    
    async def _analyze_news_sentiment(self, news: NewsItem) -> Dict[str, any]:
        """
        Analisa sentimento de uma notícia específica
        """
        try:
            # Em produção, isso usaria modelos de NLP reais
            # Aqui simulamos a análise baseada em palavras-chave
            
            # Calcula relevância baseada em palavras-chave
            relevance = self._calculate_relevance(news.title + " " + news.content)
            
            # Analisa sentimento baseado em palavras-chave
            sentiment_score = self._calculate_sentiment_score(news.title + " " + news.content)
            
            # Determina impacto por moeda
            currency_impact = self._calculate_currency_impact(news.title + " " + news.content)
            
            # Determina label do sentimento
            sentiment_label = self._get_sentiment_label(sentiment_score)
            
            return {
                "score": sentiment_score,
                "label": sentiment_label,
                "currency_impact": currency_impact,
                "relevance": relevance
            }
            
        except Exception as e:
            logger.error(f"❌ Erro na análise de sentimento da notícia: {e}")
            return {
                "score": 0.0,
                "label": "NEUTRAL",
                "currency_impact": {},
                "relevance": 0.5
            }
    
    def _calculate_relevance(self, text: str) -> float:
        """
        Calcula relevância da notícia baseada em palavras-chave
        """
        text_lower = text.lower()
        keyword_matches = sum(1 for keyword in self.forex_keywords if keyword in text_lower)
        
        # Normaliza relevância entre 0 e 1
        relevance = min(keyword_matches / len(self.forex_keywords), 1.0)
        
        # Ajusta baseado na fonte
        if any(source in text_lower for source in self.news_sources):
            relevance *= 1.2
        
        return min(relevance, 1.0)
    
    def _calculate_sentiment_score(self, text: str) -> float:
        """
        Calcula score de sentimento baseado em palavras-chave
        """
        text_lower = text.lower()
        
        # Palavras positivas
        positive_words = [
            "alta", "crescimento", "forte", "recuperação", "melhora", "otimismo",
            "alta", "growth", "strong", "recovery", "improvement", "optimism",
            "bullish", "rally", "surge", "gain", "positive", "favorable"
        ]
        
        # Palavras negativas
        negative_words = [
            "queda", "queda", "fraco", "recessão", "piora", "pessimismo",
            "fall", "decline", "weak", "recession", "worsening", "pessimism",
            "bearish", "crash", "drop", "loss", "negative", "unfavorable"
        ]
        
        # Conta palavras
        positive_count = sum(1 for word in positive_words if word in text_lower)
        negative_count = sum(1 for word in negative_words if word in text_lower)
        
        # Calcula score entre -1 e 1
        if positive_count == 0 and negative_count == 0:
            return 0.0
        
        total_words = positive_count + negative_count
        sentiment_score = (positive_count - negative_count) / total_words
        
        return round(sentiment_score, 3)
    
    def _calculate_currency_impact(self, text: str) -> Dict[str, float]:
        """
        Calcula impacto da notícia em cada moeda
        """
        text_lower = text.lower()
        currency_impact = {}
        
        for currency, keywords in self.currency_mapping.items():
            impact = 0.0
            
            # Verifica se a moeda é mencionada
            if any(keyword in text_lower for keyword in keywords):
                # Calcula impacto baseado no sentimento geral
                base_impact = 0.3
                
                # Ajusta baseado em palavras específicas
                if "alta" in text_lower or "growth" in text_lower:
                    impact = base_impact
                elif "queda" in text_lower or "decline" in text_lower:
                    impact = -base_impact
                else:
                    impact = 0.0
                
                # Normaliza entre -1 e 1
                impact = max(min(impact, 1.0), -1.0)
            
            currency_impact[currency] = round(impact, 3)
        
        return currency_impact
    
    def _get_sentiment_label(self, score: float) -> str:
        """
        Converte score numérico em label de sentimento
        """
        if score >= 0.3:
            return "POSITIVE"
        elif score <= -0.3:
            return "NEGATIVE"
        else:
            return "NEUTRAL"
    
    def _get_market_mood(self, sentiment_score: float) -> str:
        """
        Determina o humor geral do mercado
        """
        if sentiment_score >= 0.5:
            return "Bullish - Mercado otimista"
        elif sentiment_score >= 0.2:
            return "Slightly Bullish - Levemente otimista"
        elif sentiment_score >= -0.2:
            return "Neutral - Mercado neutro"
        elif sentiment_score >= -0.5:
            return "Slightly Bearish - Levemente pessimista"
        else:
            return "Bearish - Mercado pessimista"
    
    def _generate_trading_recommendations(self, sentiment_score: float, currency_impacts: Dict[str, float]) -> List[str]:
        """
        Gera recomendações de trading baseadas no sentimento
        """
        recommendations = []
        
        if sentiment_score > 0.3:
            recommendations.append("Considerar posições longas em pares USD")
            recommendations.append("Focar em moedas com impacto positivo")
        elif sentiment_score < -0.3:
            recommendations.append("Considerar posições short em pares USD")
            recommendations.append("Focar em moedas com impacto negativo")
        else:
            recommendations.append("Mercado neutro - aguardar sinais mais claros")
            recommendations.append("Focar em análise técnica para entradas")
        
        # Recomendações específicas por moeda
        for currency, impact in currency_impacts.items():
            if abs(impact) > 0.2:
                if impact > 0:
                    recommendations.append(f"Favorável para {currency} - considerar compra")
                else:
                    recommendations.append(f"Desfavorável para {currency} - considerar venda")
        
        return recommendations
    
    def _get_default_sentiment(self) -> Dict[str, any]:
        """
        Retorna sentimento padrão quando não há dados
        """
        return {
            "timestamp": datetime.now().isoformat(),
            "overall_sentiment": "NEUTRAL",
            "sentiment_score": 0.0,
            "currency_impacts": {currency: 0.0 for currency in self.currency_mapping.keys()},
            "total_news_analyzed": 0,
            "top_news": [],
            "market_mood": "Neutral - Dados insuficientes",
            "trading_recommendations": ["Aguardar mais dados para análise"]
        }
    
    async def get_news_summary(self, hours: int = 24) -> Dict[str, any]:
        """
        Obtém resumo das notícias das últimas horas
        """
        try:
            # Simula resumo de notícias
            summary = {
                "period": f"Últimas {hours} horas",
                "total_news": np.random.randint(15, 30),
                "positive_news": np.random.randint(5, 12),
                "negative_news": np.random.randint(3, 10),
                "neutral_news": np.random.randint(5, 15),
                "top_headlines": [
                    "Fed mantém taxas estáveis em reunião de maio",
                    "ECB sinaliza possível corte de juros em junho",
                    "Dados de emprego dos EUA superam expectativas",
                    "Incerteza política na Europa afeta Euro",
                    "BoJ mantém política monetária ultra-expansiva"
                ]
            }
            
            return summary
            
        except Exception as e:
            logger.error(f"❌ Erro ao gerar resumo: {e}")
            return {"error": str(e)}
