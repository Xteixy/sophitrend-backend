# 🚀 SOPHITREND - Sistema de IA Generativa Avançada
# GPT-4, Multi-Modal AI, Auto-ML, Sentiment Analysis Avançado

import asyncio
import aiohttp
import logging
import json
import os
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.model_selection import GridSearchCV, cross_val_score
from sklearn.metrics import mean_squared_error, r2_score
import joblib
import hashlib
import re
from collections import defaultdict
import threading
import time

logger = logging.getLogger(__name__)

@dataclass
class NewsAnalysis:
    headline: str
    content: str
    sentiment_score: float
    confidence: float
    impact_level: str  # 'HIGH', 'MEDIUM', 'LOW'
    market_relevance: float
    entities: List[str]
    context_analysis: str
    trading_implications: str
    timestamp: datetime
    source: str
    url: str

@dataclass
class SocialSentiment:
    platform: str  # 'twitter', 'reddit', 'telegram', 'discord'
    content: str
    author: str
    followers_count: int
    influence_score: float
    sentiment_score: float
    market_impact: float
    hashtags: List[str]
    mentions: List[str]
    timestamp: datetime
    engagement_metrics: Dict[str, int]

@dataclass
class MultiModalAnalysis:
    symbol: str
    timestamp: datetime
    chart_analysis: Dict[str, Any]
    news_sentiment: Dict[str, Any]
    social_sentiment: Dict[str, Any]
    technical_indicators: Dict[str, Any]
    consensus_signal: str
    confidence_score: float
    market_context: str
    risk_assessment: Dict[str, Any]

@dataclass
class AutoMLResult:
    model_name: str
    performance_metrics: Dict[str, float]
    hyperparameters: Dict[str, Any]
    feature_importance: Dict[str, float]
    training_time: float
    validation_score: float
    last_updated: datetime
    improvement_rate: float

class GenerativeAISystem:
    def __init__(self):
        # Configurações de APIs
        self.openai_api_key = os.getenv('OPENAI_API_KEY')
        self.openai_base_url = os.getenv('OPENAI_BASE_URL', 'https://api.openai.com/v1')
        
        # Configurações de redes sociais
        self.twitter_bearer_token = os.getenv('TWITTER_BEARER_TOKEN')
        self.reddit_client_id = os.getenv('REDDIT_CLIENT_ID')
        self.reddit_client_secret = os.getenv('REDDIT_CLIENT_SECRET')
        self.telegram_bot_token = os.getenv('TELEGRAM_BOT_TOKEN')
        
        # Cache e rate limiting
        self.cache: Dict[str, Tuple[Any, datetime]] = {}
        self.cache_ttl = timedelta(minutes=15)
        self.rate_limit_tracker = defaultdict(list)
        
        # Auto-ML
        self.models: Dict[str, Any] = {}
        self.performance_history: Dict[str, List[float]] = defaultdict(list)
        self.auto_optimization_enabled = True
        
        # Threading para processamento paralelo
        self.analysis_queue = asyncio.Queue()
        self.processing_threads = []
        self.max_threads = 4
        
        logger.info("🧠 Sistema de IA Generativa Avançada inicializado")

    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()

    # ==================== GPT-4 INTEGRATION ====================
    
    async def analyze_news_with_gpt4(self, news_data: Dict[str, Any]) -> NewsAnalysis:
        """Análise contextual de notícias usando GPT-4"""
        try:
            if not self.openai_api_key:
                logger.warning("❌ OpenAI API key não configurada")
                return self._fallback_news_analysis(news_data)
            
            prompt = self._create_news_analysis_prompt(news_data)
            
            async with self.session.post(
                f"{self.openai_base_url}/chat/completions",
                headers={
                    "Authorization": f"Bearer {self.openai_api_key}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": "gpt-4",
                    "messages": [
                        {
                            "role": "system",
                            "content": "Você é um analista financeiro especialista em Forex. Analise notícias e forneça insights de trading."
                        },
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    "max_tokens": 1000,
                    "temperature": 0.3
                }
            ) as response:
                if response.status == 200:
                    result = await response.json()
                    analysis = self._parse_gpt4_news_response(result, news_data)
                    logger.info(f"✅ Análise GPT-4 concluída para: {news_data.get('headline', 'N/A')}")
                    return analysis
                else:
                    logger.error(f"❌ Erro na API OpenAI: {response.status}")
                    return self._fallback_news_analysis(news_data)
                    
        except Exception as e:
            logger.error(f"❌ Erro na análise GPT-4: {e}")
            return self._fallback_news_analysis(news_data)

    def _create_news_analysis_prompt(self, news_data: Dict[str, Any]) -> str:
        """Cria prompt otimizado para análise de notícias"""
        headline = news_data.get('headline', '')
        content = news_data.get('content', '')
        symbol = news_data.get('symbol', '')
        
        prompt = f"""
        Analise esta notícia financeira e forneça:
        
        NOTÍCIA: {headline}
        CONTEÚDO: {content}
        PAR DE MOEDAS: {symbol}
        
        Responda em formato JSON com:
        - sentiment_score: -1 a 1 (negativo a positivo)
        - confidence: 0 a 1
        - impact_level: "HIGH", "MEDIUM", ou "LOW"
        - market_relevance: 0 a 1
        - entities: lista de entidades mencionadas
        - context_analysis: análise contextual da notícia
        - trading_implications: implicações para trading
        """
        return prompt

    def _parse_gpt4_news_response(self, response: Dict, original_news: Dict) -> NewsAnalysis:
        """Parse da resposta do GPT-4"""
        try:
            content = response['choices'][0]['message']['content']
            analysis_data = json.loads(content)
            
            return NewsAnalysis(
                headline=original_news.get('headline', ''),
                content=original_news.get('content', ''),
                sentiment_score=analysis_data.get('sentiment_score', 0.0),
                confidence=analysis_data.get('confidence', 0.5),
                impact_level=analysis_data.get('impact_level', 'MEDIUM'),
                market_relevance=analysis_data.get('market_relevance', 0.5),
                entities=analysis_data.get('entities', []),
                context_analysis=analysis_data.get('context_analysis', ''),
                trading_implications=analysis_data.get('trading_implications', ''),
                timestamp=datetime.now(),
                source=original_news.get('source', ''),
                url=original_news.get('url', '')
            )
        except Exception as e:
            logger.error(f"❌ Erro ao parsear resposta GPT-4: {e}")
            return self._fallback_news_analysis(original_news)

    # ==================== MULTI-MODAL AI ====================
    
    async def perform_multi_modal_analysis(self, symbol: str) -> MultiModalAnalysis:
        """Análise simultânea de gráficos, notícias e dados sociais"""
        try:
            # Executa análises em paralelo
            tasks = [
                self._analyze_chart_patterns(symbol),
                self._analyze_news_sentiment(symbol),
                self._analyze_social_sentiment(symbol),
                self._get_technical_indicators(symbol)
            ]
            
            results = await asyncio.gather(*tasks, return_exceptions=True)
            
            # Processa resultados
            chart_analysis = results[0] if not isinstance(results[0], Exception) else {}
            news_sentiment = results[1] if not isinstance(results[1], Exception) else {}
            social_sentiment = results[2] if not isinstance(results[2], Exception) else {}
            technical_indicators = results[3] if not isinstance(results[3], Exception) else {}
            
            # Gera consenso
            consensus_signal, confidence_score = self._generate_consensus(
                chart_analysis, news_sentiment, social_sentiment, technical_indicators
            )
            
            analysis = MultiModalAnalysis(
                symbol=symbol,
                timestamp=datetime.now(),
                chart_analysis=chart_analysis,
                news_sentiment=news_sentiment,
                social_sentiment=social_sentiment,
                technical_indicators=technical_indicators,
                consensus_signal=consensus_signal,
                confidence_score=confidence_score,
                market_context=self._analyze_market_context(symbol),
                risk_assessment=self._assess_risk(chart_analysis, news_sentiment, social_sentiment)
            )
            
            logger.info(f"✅ Análise Multi-Modal concluída para {symbol}")
            return analysis
            
        except Exception as e:
            logger.error(f"❌ Erro na análise Multi-Modal: {e}")
            return self._create_fallback_analysis(symbol)

    async def _analyze_chart_patterns(self, symbol: str) -> Dict[str, Any]:
        """Análise de padrões de gráficos usando IA"""
        try:
            # Simula análise de padrões (em produção, usaria visão computacional)
            patterns = {
                'support_resistance': self._identify_support_resistance(symbol),
                'trend_lines': self._identify_trend_lines(symbol),
                'chart_patterns': self._identify_chart_patterns(symbol),
                'volume_analysis': self._analyze_volume_patterns(symbol),
                'price_action': self._analyze_price_action(symbol)
            }
            return patterns
        except Exception as e:
            logger.error(f"❌ Erro na análise de gráficos: {e}")
            return {}

    async def _analyze_news_sentiment(self, symbol: str) -> Dict[str, Any]:
        """Análise de sentimento de notícias"""
        try:
            # Busca notícias recentes sobre o símbolo
            news_data = await self._fetch_recent_news(symbol)
            
            if not news_data:
                return {'sentiment_score': 0.0, 'confidence': 0.0, 'news_count': 0}
            
            # Analisa cada notícia com GPT-4
            analyses = []
            for news in news_data[:5]:  # Limita a 5 notícias mais recentes
                analysis = await self.analyze_news_with_gpt4(news)
                analyses.append(analysis)
            
            # Calcula sentimento agregado
            avg_sentiment = np.mean([a.sentiment_score for a in analyses])
            avg_confidence = np.mean([a.confidence for a in analyses])
            
            return {
                'sentiment_score': avg_sentiment,
                'confidence': avg_confidence,
                'news_count': len(analyses),
                'analyses': [asdict(a) for a in analyses]
            }
            
        except Exception as e:
            logger.error(f"❌ Erro na análise de notícias: {e}")
            return {'sentiment_score': 0.0, 'confidence': 0.0, 'news_count': 0}

    async def _analyze_social_sentiment(self, symbol: str) -> Dict[str, Any]:
        """Análise de sentimento de redes sociais"""
        try:
            # Busca dados de múltiplas plataformas
            twitter_data = await self.fetch_twitter_sentiment(symbol)
            reddit_data = await self.fetch_reddit_sentiment(symbol)
            telegram_data = await self.fetch_telegram_sentiment(symbol)
            
            # Combina análises
            all_sentiments = []
            if twitter_data:
                all_sentiments.extend(twitter_data)
            if reddit_data:
                all_sentiments.extend(reddit_data)
            if telegram_data:
                all_sentiments.extend(telegram_data)
            
            if not all_sentiments:
                return {'sentiment_score': 0.0, 'confidence': 0.0, 'posts_count': 0}
            
            # Calcula sentimento agregado
            avg_sentiment = np.mean([s.sentiment_score for s in all_sentiments])
            avg_confidence = np.mean([s.confidence for s in all_sentiments])
            
            return {
                'sentiment_score': avg_sentiment,
                'confidence': avg_confidence,
                'posts_count': len(all_sentiments),
                'platform_breakdown': {
                    'twitter': len(twitter_data) if twitter_data else 0,
                    'reddit': len(reddit_data) if reddit_data else 0,
                    'telegram': len(telegram_data) if telegram_data else 0
                },
                'top_influencers': self._identify_top_influencers(all_sentiments)
            }
            
        except Exception as e:
            logger.error(f"❌ Erro na análise social: {e}")
            return {'sentiment_score': 0.0, 'confidence': 0.0, 'posts_count': 0}

    # ==================== AUTO-ML SYSTEM ====================
    
    def train_auto_ml_model(self, symbol: str, historical_data: pd.DataFrame, 
                           target_column: str = 'price_change') -> AutoMLResult:
        """Sistema que se auto-otimiza baseado nos resultados de trading"""
        try:
            start_time = time.time()
            
            # Prepara dados
            X, y = self._prepare_features(historical_data, target_column)
            
            # Define modelos candidatos
            models = {
                'random_forest': RandomForestRegressor(random_state=42),
                'gradient_boosting': GradientBoostingRegressor(random_state=42)
            }
            
            # Define hiperparâmetros para otimização
            param_grids = {
                'random_forest': {
                    'n_estimators': [50, 100, 200],
                    'max_depth': [10, 20, None],
                    'min_samples_split': [2, 5, 10]
                },
                'gradient_boosting': {
                    'n_estimators': [50, 100, 200],
                    'learning_rate': [0.01, 0.1, 0.2],
                    'max_depth': [3, 5, 7]
                }
            }
            
            best_model = None
            best_score = -float('inf')
            best_params = {}
            best_model_name = ''
            
            # Testa cada modelo com GridSearch
            for model_name, model in models.items():
                logger.info(f"🔍 Otimizando {model_name}...")
                
                grid_search = GridSearchCV(
                    model, param_grids[model_name], 
                    cv=5, scoring='r2', n_jobs=-1
                )
                grid_search.fit(X, y)
                
                if grid_search.best_score_ > best_score:
                    best_score = grid_search.best_score_
                    best_model = grid_search.best_estimator_
                    best_params = grid_search.best_params_
                    best_model_name = model_name
            
            # Calcula métricas de performance
            cv_scores = cross_val_score(best_model, X, y, cv=5)
            y_pred = best_model.predict(X)
            mse = mean_squared_error(y, y_pred)
            r2 = r2_score(y, y_pred)
            
            # Calcula importância das features
            if hasattr(best_model, 'feature_importances_'):
                feature_importance = dict(zip(X.columns, best_model.feature_importances_))
            else:
                feature_importance = {}
            
            # Salva modelo
            safe_symbol = symbol.replace('/', '_').replace('\\', '_')
            model_filename = f"models/{safe_symbol}_{best_model_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.joblib"
            os.makedirs('models', exist_ok=True)
            joblib.dump(best_model, model_filename)
            
            # Atualiza histórico de performance
            self.performance_history[symbol].append(best_score)
            
            # Calcula taxa de melhoria
            improvement_rate = 0.0
            if len(self.performance_history[symbol]) > 1:
                improvement_rate = (best_score - self.performance_history[symbol][-2]) / self.performance_history[symbol][-2] * 100
            
            result = AutoMLResult(
                model_name=best_model_name,
                performance_metrics={
                    'cv_score': best_score,
                    'cv_std': cv_scores.std(),
                    'mse': mse,
                    'r2': r2
                },
                hyperparameters=best_params,
                feature_importance=feature_importance,
                training_time=time.time() - start_time,
                validation_score=best_score,
                last_updated=datetime.now(),
                improvement_rate=improvement_rate
            )
            
            # Salva modelo na memória
            self.models[symbol] = best_model
            
            logger.info(f"✅ Modelo Auto-ML treinado para {symbol}: {best_score:.4f}")
            return result
            
        except Exception as e:
            logger.error(f"❌ Erro no treinamento Auto-ML: {e}")
            return None

    def auto_optimize_models(self):
        """Otimização automática baseada em performance"""
        try:
            if not self.auto_optimization_enabled:
                return
            
            logger.info("🔄 Iniciando otimização automática de modelos...")
            
            for symbol, performance_history in self.performance_history.items():
                if len(performance_history) < 3:
                    continue
                
                # Verifica se performance está decaindo
                recent_performance = performance_history[-3:]
                if all(recent_performance[i] < recent_performance[i-1] for i in range(1, len(recent_performance))):
                    logger.warning(f"⚠️ Performance decaindo para {symbol}, agendando retreinamento...")
                    # Agenda retreinamento
                    self._schedule_retraining(symbol)
                    
        except Exception as e:
            logger.error(f"❌ Erro na otimização automática: {e}")

    # ==================== SENTIMENT ANALYSIS AVANÇADO ====================
    
    async def fetch_twitter_sentiment(self, symbol: str) -> List[SocialSentiment]:
        """Análise de sentimento do Twitter"""
        try:
            if not self.twitter_bearer_token:
                return []
            
            # Busca tweets sobre o símbolo
            query = f"${symbol.replace('/', '')} OR {symbol} -is:retweet"
            
            async with self.session.get(
                "https://api.twitter.com/2/tweets/search/recent",
                headers={"Authorization": f"Bearer {self.twitter_bearer_token}"},
                params={
                    "query": query,
                    "max_results": 100,
                    "tweet.fields": "created_at,public_metrics,author_id",
                    "user.fields": "public_metrics"
                }
            ) as response:
                if response.status == 200:
                    data = await response.json()
                    return self._process_twitter_data(data, symbol)
                else:
                    logger.warning(f"⚠️ Erro na API Twitter: {response.status}")
                    return []
                    
        except Exception as e:
            logger.error(f"❌ Erro ao buscar dados Twitter: {e}")
            return []

    async def fetch_reddit_sentiment(self, symbol: str) -> List[SocialSentiment]:
        """Análise de sentimento do Reddit"""
        try:
            if not self.reddit_client_id or not self.reddit_client_secret:
                return []
            
            # Busca posts do Reddit sobre Forex/trading
            subreddits = ['Forex', 'Trading', 'investing']
            all_posts = []
            
            for subreddit in subreddits:
                posts = await self._fetch_reddit_posts(subreddit, symbol)
                all_posts.extend(posts)
            
            return all_posts
            
        except Exception as e:
            logger.error(f"❌ Erro ao buscar dados Reddit: {e}")
            return []

    async def fetch_telegram_sentiment(self, symbol: str) -> List[SocialSentiment]:
        """Análise de sentimento do Telegram"""
        try:
            if not self.telegram_bot_token:
                return []
            
            # Busca mensagens de canais de trading
            channels = ['@forex_signals', '@trading_signals', '@crypto_signals']
            all_messages = []
            
            for channel in channels:
                messages = await self._fetch_telegram_messages(channel, symbol)
                all_messages.extend(messages)
            
            return all_messages
            
        except Exception as e:
            logger.error(f"❌ Erro ao buscar dados Telegram: {e}")
            return []

    # ==================== MÉTODOS AUXILIARES ====================
    
    def _fallback_news_analysis(self, news_data: Dict[str, Any]) -> NewsAnalysis:
        """Análise de fallback quando GPT-4 não está disponível"""
        return NewsAnalysis(
            headline=news_data.get('headline', ''),
            content=news_data.get('content', ''),
            sentiment_score=0.0,
            confidence=0.3,
            impact_level='MEDIUM',
            market_relevance=0.5,
            entities=[],
            context_analysis='Análise básica (GPT-4 não disponível)',
            trading_implications='Monitorar impacto no mercado',
            timestamp=datetime.now(),
            source=news_data.get('source', ''),
            url=news_data.get('url', '')
        )

    def _generate_consensus(self, chart_analysis: Dict, news_sentiment: Dict, 
                           social_sentiment: Dict, technical_indicators: Dict) -> Tuple[str, float]:
        """Gera sinal de consenso baseado em múltiplas análises"""
        try:
            signals = []
            weights = []
            
            # Chart patterns
            if chart_analysis.get('trend_direction'):
                signals.append(1 if chart_analysis['trend_direction'] == 'UP' else -1)
                weights.append(0.3)
            
            # News sentiment
            if 'sentiment_score' in news_sentiment:
                signals.append(news_sentiment['sentiment_score'])
                weights.append(0.25)
            
            # Social sentiment
            if 'sentiment_score' in social_sentiment:
                signals.append(social_sentiment['sentiment_score'])
                weights.append(0.2)
            
            # Technical indicators
            if technical_indicators.get('rsi_signal'):
                signals.append(1 if technical_indicators['rsi_signal'] == 'BUY' else -1)
                weights.append(0.25)
            
            if not signals:
                return 'NEUTRAL', 0.5
            
            # Calcula consenso ponderado
            weighted_signal = np.average(signals, weights=weights)
            confidence = min(abs(weighted_signal), 1.0)
            
            if weighted_signal > 0.3:
                consensus = 'BUY'
            elif weighted_signal < -0.3:
                consensus = 'SELL'
            else:
                consensus = 'NEUTRAL'
            
            return consensus, confidence
            
        except Exception as e:
            logger.error(f"❌ Erro ao gerar consenso: {e}")
            return 'NEUTRAL', 0.5

    def _prepare_features(self, data: pd.DataFrame, target_column: str) -> Tuple[pd.DataFrame, pd.Series]:
        """Prepara features para treinamento"""
        # Remove colunas não numéricas e target
        numeric_columns = data.select_dtypes(include=[np.number]).columns
        feature_columns = [col for col in numeric_columns if col != target_column]
        
        X = data[feature_columns].fillna(0)
        y = data[target_column]
        
        return X, y

    def _schedule_retraining(self, symbol: str):
        """Agenda retreinamento de modelo"""
        logger.info(f"📅 Agendando retreinamento para {symbol}")
        # Em produção, usaria um scheduler como Celery ou APScheduler

    # Métodos de análise técnica (simulados)
    def _identify_support_resistance(self, symbol: str) -> Dict[str, float]:
        return {'support': 1.1000, 'resistance': 1.1200}
    
    def _identify_trend_lines(self, symbol: str) -> Dict[str, Any]:
        return {'trend_direction': 'UP', 'strength': 0.7}
    
    def _identify_chart_patterns(self, symbol: str) -> List[str]:
        return ['ascending_triangle', 'bull_flag']
    
    def _analyze_volume_patterns(self, symbol: str) -> Dict[str, Any]:
        return {'volume_trend': 'increasing', 'divergence': False}
    
    def _analyze_price_action(self, symbol: str) -> Dict[str, Any]:
        return {'momentum': 'strong', 'volatility': 'medium'}
    
    def _get_technical_indicators(self, symbol: str) -> Dict[str, Any]:
        return {'rsi': 65, 'macd': 0.002, 'rsi_signal': 'BUY'}
    
    def _analyze_market_context(self, symbol: str) -> str:
        return "Mercado em tendência de alta com volume crescente"
    
    def _assess_risk(self, chart_analysis: Dict, news_sentiment: Dict, 
                     social_sentiment: Dict) -> Dict[str, Any]:
        return {'risk_level': 'MEDIUM', 'stop_loss': 0.02, 'take_profit': 0.04}
    
    def _create_fallback_analysis(self, symbol: str) -> MultiModalAnalysis:
        return MultiModalAnalysis(
            symbol=symbol,
            timestamp=datetime.now(),
            chart_analysis={},
            news_sentiment={'sentiment_score': 0.0, 'confidence': 0.0},
            social_sentiment={'sentiment_score': 0.0, 'confidence': 0.0},
            technical_indicators={},
            consensus_signal='NEUTRAL',
            confidence_score=0.5,
            market_context='Análise não disponível',
            risk_assessment={'risk_level': 'UNKNOWN'}
        )
    
    async def _fetch_recent_news(self, symbol: str) -> List[Dict[str, Any]]:
        """Busca notícias recentes (simulado)"""
        return [
            {
                'headline': f'Notícia sobre {symbol}',
                'content': f'Análise de mercado para {symbol}',
                'source': 'Reuters',
                'url': 'https://example.com',
                'symbol': symbol
            }
        ]
    
    def _process_twitter_data(self, data: Dict, symbol: str) -> List[SocialSentiment]:
        """Processa dados do Twitter"""
        sentiments = []
        # Implementação simplificada
        return sentiments
    
    async def _fetch_reddit_posts(self, subreddit: str, symbol: str) -> List[SocialSentiment]:
        """Busca posts do Reddit"""
        # Implementação simplificada
        return []
    
    async def _fetch_telegram_messages(self, channel: str, symbol: str) -> List[SocialSentiment]:
        """Busca mensagens do Telegram"""
        # Implementação simplificada
        return []
    
    def _identify_top_influencers(self, sentiments: List[SocialSentiment]) -> List[str]:
        """Identifica top influenciadores"""
        if not sentiments:
            return []
        
        # Ordena por influência
        sorted_sentiments = sorted(sentiments, key=lambda x: x.influence_score, reverse=True)
        return [s.author for s in sorted_sentiments[:5]]

    def get_system_status(self) -> Dict[str, Any]:
        """Status do sistema de IA Generativa"""
        return {
            'openai_configured': bool(self.openai_api_key),
            'twitter_configured': bool(self.twitter_bearer_token),
            'reddit_configured': bool(self.reddit_client_id and self.reddit_client_secret),
            'telegram_configured': bool(self.telegram_bot_token),
            'models_trained': len(self.models),
            'auto_optimization_enabled': self.auto_optimization_enabled,
            'cache_size': len(self.cache),
            'performance_history': {k: len(v) for k, v in self.performance_history.items()}
        }
