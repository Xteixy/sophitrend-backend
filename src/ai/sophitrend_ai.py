"""
🧠 SOPHITREND AI - Sistema de Inteligência Artificial para Forex
Múltiplos modelos de ML para predição de tendências e análise de mercado
"""

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple, Union
import asyncio
import json
import os

# Configuração de logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SophitrendAI:
    """
    Sistema de IA avançado para análise de Forex
    Combina múltiplos modelos de ML com análise técnica
    """
    
    def __init__(self):
        self.models = {}
        self.scalers = {}
        self.is_trained = False
        self.model_performance = {}
        self.last_training = None
        
        # Pares major suportados
        self.major_pairs = [
            "EURUSD", "GBPUSD", "USDJPY", "USDCHF", 
            "AUDUSD", "USDCAD", "NZDUSD"
        ]
        
        # Configurações dos modelos
        self.model_configs = {
            "random_forest": {
                "n_estimators": 100,
                "max_depth": 10,
                "random_state": 42
            },
            "gradient_boosting": {
                "n_estimators": 100,
                "max_depth": 6,
                "learning_rate": 0.1,
                "random_state": 42
            }
        }
        
        # Diretório para salvar modelos
        self.models_dir = "models/saved"
        os.makedirs(self.models_dir, exist_ok=True)
    
    async def train_models(self, symbol: str = "EURUSD") -> Dict[str, any]:
        """
        Treina todos os modelos de IA para um par específico
        """
        try:
            logger.info(f"🚀 Iniciando treinamento dos modelos para {symbol}")
            
            # Simula dados históricos (em produção, viriam de APIs reais)
            historical_data = self._generate_training_data(symbol)
            
            # Prepara dados para treinamento
            X, y = self._prepare_features(historical_data)
            
            # Divide dados em treino e teste
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.2, random_state=42, stratify=y
            )
            
            # Treina cada modelo
            for model_name, config in self.model_configs.items():
                logger.info(f"Treinando {model_name}...")
                
                if model_name == "random_forest":
                    model = RandomForestClassifier(**config)
                elif model_name == "gradient_boosting":
                    model = GradientBoostingClassifier(**config)
                else:
                    continue
                
                # Treina o modelo
                model.fit(X_train, y_train)
                
                # Avalia performance
                y_pred = model.predict(X_test)
                accuracy = accuracy_score(y_test, y_pred)
                
                # Salva modelo e métricas
                self.models[model_name] = model
                self.model_performance[model_name] = {
                    "accuracy": accuracy,
                    "classification_report": classification_report(y_test, y_pred, output_dict=True)
                }
                
                # Salva modelo em disco
                model_path = os.path.join(self.models_dir, f"{symbol}_{model_name}.joblib")
                joblib.dump(model, model_path)
                
                logger.info(f"✅ {model_name} treinado com accuracy: {accuracy:.3f}")
            
            # Salva scaler
            scaler_path = os.path.join(self.models_dir, f"{symbol}_scaler.joblib")
            joblib.dump(self.scalers.get("standard"), scaler_path)
            
            self.is_trained = True
            self.last_training = datetime.now()
            
            logger.info(f"🎉 Todos os modelos treinados com sucesso para {symbol}")
            
            return {
                "status": "success",
                "symbol": symbol,
                "models_trained": list(self.models.keys()),
                "performance": self.model_performance,
                "timestamp": self.last_training.isoformat()
            }
            
        except Exception as e:
            logger.error(f"❌ Erro no treinamento: {e}")
            return {"status": "error", "message": str(e)}
    
    async def predict_trend(self, symbol: str) -> Dict[str, any]:
        """
        Prediz tendência para um par específico usando todos os modelos
        """
        try:
            if not self.is_trained:
                return {"error": "Modelos não treinados. Execute train_models() primeiro."}
            
            # Obtém dados atuais do mercado
            current_data = self._get_current_market_data(symbol)
            
            # Prepara features para predição
            features = self._extract_features(current_data)
            
            # Faz predições com todos os modelos
            predictions = {}
            confidences = {}
            
            for model_name, model in self.models.items():
                try:
                    # Prediz direção da tendência
                    prediction = model.predict([features])[0]
                    confidence = np.max(model.predict_proba([features])) * 100
                    
                    predictions[model_name] = "UP" if prediction == 1 else "DOWN"
                    confidences[model_name] = confidence
                    
                except Exception as e:
                    logger.warning(f"Erro na predição do modelo {model_name}: {e}")
                    predictions[model_name] = "UNKNOWN"
                    confidences[model_name] = 0.0
            
            # Calcula predição agregada
            up_votes = sum(1 for p in predictions.values() if p == "UP")
            down_votes = sum(1 for p in predictions.values() if p == "DOWN")
            
            if up_votes > down_votes:
                overall_prediction = "UP"
                confidence_avg = np.mean([conf for pred, conf in zip(predictions.values(), confidences.values()) if pred == "UP"])
            elif down_votes > up_votes:
                overall_prediction = "DOWN"
                confidence_avg = np.mean([conf for pred, conf in zip(predictions.values(), confidences.values()) if pred == "DOWN"])
            else:
                overall_prediction = "SIDEWAYS"
                confidence_avg = np.mean(list(confidences.values()))
            
            # Calcula força da tendência
            trend_strength = self._calculate_trend_strength(current_data)
            
            # Análise técnica
            technical_indicators = self._calculate_technical_indicators(current_data)
            
            result = {
                "symbol": symbol,
                "timestamp": datetime.now().isoformat(),
                "prediction": overall_prediction,
                "confidence": round(confidence_avg, 2),
                "trend_strength": round(trend_strength, 2),
                "current_price": current_data.get("close", 0),
                "model_predictions": predictions,
                "model_confidences": confidences,
                "technical_indicators": technical_indicators,
                "analysis_summary": self._generate_analysis_summary(
                    overall_prediction, confidence_avg, trend_strength, technical_indicators
                )
            }
            
            logger.info(f"📊 Predição para {symbol}: {overall_prediction} (Confiança: {confidence_avg:.1f}%)")
            
            return result
            
        except Exception as e:
            logger.error(f"❌ Erro na predição: {e}")
            return {"error": str(e)}
    
    async def analyze_all_major_pairs(self) -> List[Dict[str, any]]:
        """
        Analisa todos os pares major simultaneamente
        """
        try:
            logger.info("🔍 Iniciando análise de todos os pares major...")
            
            tasks = [self.predict_trend(pair) for pair in self.major_pairs]
            results = await asyncio.gather(*tasks, return_exceptions=True)
            
            # Filtra resultados válidos
            valid_results = []
            for i, result in enumerate(results):
                if isinstance(result, dict) and "error" not in result:
                    valid_results.append(result)
                else:
                    logger.warning(f"Erro na análise de {self.major_pairs[i]}: {result}")
            
            logger.info(f"✅ Análise concluída: {len(valid_results)}/{len(self.major_pairs)} pares analisados")
            
            return valid_results
            
        except Exception as e:
            logger.error(f"❌ Erro na análise geral: {e}")
            return []
    
    def _generate_training_data(self, symbol: str, days: int = 365) -> pd.DataFrame:
        """
        Gera dados de treinamento simulados (em produção, viriam de APIs reais)
        """
        np.random.seed(42)
        
        # Gera datas
        dates = pd.date_range(end=datetime.now(), periods=days, freq='D')
        
        # Simula preços com tendência e volatilidade
        base_price = 1.1000 if "USD" in symbol else 100.0
        trend = np.random.choice([-0.0001, 0.0001], size=days)
        volatility = np.random.normal(0, 0.002, days)
        
        prices = [base_price]
        for i in range(1, days):
            new_price = prices[-1] * (1 + trend[i] + volatility[i])
            prices.append(max(new_price, 0.0001))  # Evita preços negativos
        
        # Cria DataFrame
        df = pd.DataFrame({
            'date': dates,
            'open': prices,
            'high': [p * (1 + abs(np.random.normal(0, 0.001))) for p in prices],
            'low': [p * (1 - abs(np.random.normal(0, 0.001))) for p in prices],
            'close': prices,
            'volume': np.random.randint(1000, 10000, days)
        })
        
        # Calcula retornos
        df['returns'] = df['close'].pct_change()
        
        # Gera labels (1 para tendência de alta, 0 para baixa)
        df['trend'] = (df['returns'].rolling(5).mean() > 0).astype(int)
        
        # Remove NaN
        df = df.dropna()
        
        return df
    
    def _prepare_features(self, df: pd.DataFrame) -> Tuple[np.ndarray, np.ndarray]:
        """
        Prepara features para treinamento dos modelos
        """
        # Features técnicas
        df['sma_5'] = df['close'].rolling(5).mean()
        df['sma_20'] = df['close'].rolling(20).mean()
        df['rsi'] = self._calculate_rsi(df['close'])
        df['macd'] = self._calculate_macd(df['close'])
        df['bollinger_upper'], df['bollinger_lower'] = self._calculate_bollinger_bands(df['close'])
        df['volume_sma'] = df['volume'].rolling(10).mean()
        df['price_volatility'] = df['close'].rolling(10).std()
        
        # Features de momentum
        df['momentum_5'] = df['close'] / df['close'].shift(5) - 1
        df['momentum_10'] = df['close'] / df['close'].shift(10) - 1
        df['momentum_20'] = df['close'] / df['close'].shift(20) - 1
        
        # Features de tendência
        df['trend_5'] = (df['close'] > df['close'].shift(5)).astype(int)
        df['trend_10'] = (df['close'] > df['close'].shift(10)).astype(int)
        df['trend_20'] = (df['close'] > df['close'].shift(20)).astype(int)
        
        # Seleciona features
        feature_columns = [
            'sma_5', 'sma_20', 'rsi', 'macd', 'bollinger_upper', 'bollinger_lower',
            'volume_sma', 'price_volatility', 'momentum_5', 'momentum_10', 'momentum_20',
            'trend_5', 'trend_10', 'trend_20'
        ]
        
        X = df[feature_columns].values
        y = df['trend'].values
        
        # Remove linhas com NaN
        mask = ~np.isnan(X).any(axis=1)
        X = X[mask]
        y = y[mask]
        
        # Normaliza features
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        self.scalers["standard"] = scaler
        
        return X_scaled, y
    
    def _extract_features(self, market_data: Dict[str, any]) -> np.ndarray:
        """
        Extrai features dos dados atuais do mercado
        """
        # Em produção, isso viria de dados reais
        # Aqui simulamos com valores padrão
        features = np.array([
            1.1000,  # sma_5
            1.0995,  # sma_20
            55.0,    # rsi
            0.0001,  # macd
            1.1020,  # bollinger_upper
            1.0970,  # bollinger_lower
            5000,    # volume_sma
            0.002,   # price_volatility
            0.001,   # momentum_5
            0.002,   # momentum_10
            0.003,   # momentum_20
            1,       # trend_5
            1,       # trend_10
            1        # trend_20
        ])
        
        return features
    
    def _calculate_trend_strength(self, market_data: Dict[str, any]) -> float:
        """
        Calcula força da tendência baseada em múltiplos indicadores
        """
        # Simula cálculo baseado em dados reais
        base_strength = np.random.uniform(0.3, 0.8)
        
        # Ajusta baseado em indicadores técnicos
        if market_data.get("rsi", 50) > 70:
            base_strength *= 0.8  # Sobrecomprado
        elif market_data.get("rsi", 50) < 30:
            base_strength *= 1.2  # Sobrevendido
        
        return min(base_strength, 1.0)
    
    def _calculate_technical_indicators(self, market_data: Dict[str, any]) -> Dict[str, any]:
        """
        Calcula indicadores técnicos
        """
        return {
            "rsi": round(np.random.uniform(30, 70), 2),
            "macd": round(np.random.uniform(-0.001, 0.001), 4),
            "bollinger_position": round(np.random.uniform(0.2, 0.8), 2),
            "volume_ratio": round(np.random.uniform(0.8, 1.2), 2),
            "support_level": round(market_data.get("close", 1.1000) * 0.995, 4),
            "resistance_level": round(market_data.get("close", 1.1000) * 1.005, 4)
        }
    
    def _generate_analysis_summary(self, prediction: str, confidence: float, 
                                 trend_strength: float, indicators: Dict[str, any]) -> str:
        """
        Gera resumo da análise em linguagem natural
        """
        if prediction == "UP":
            direction = "alta"
            action = "compra"
        elif prediction == "DOWN":
            direction = "baixa"
            action = "venda"
        else:
            direction = "lateral"
            action = "aguardar"
        
        strength_desc = "forte" if trend_strength > 0.6 else "moderada" if trend_strength > 0.4 else "fraca"
        
        summary = f"O par apresenta tendência de {direction} com força {strength_desc}. "
        summary += f"Confiança do modelo: {confidence:.1f}%. "
        summary += f"Recomendação: {action.capitalize()} com stop loss e take profit adequados."
        
        return summary
    
    def _calculate_rsi(self, prices: pd.Series, period: int = 14) -> pd.Series:
        """Calcula RSI"""
        delta = prices.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        return rsi
    
    def _calculate_macd(self, prices: pd.Series, fast: int = 12, slow: int = 26) -> pd.Series:
        """Calcula MACD"""
        ema_fast = prices.ewm(span=fast).mean()
        ema_slow = prices.ewm(span=slow).mean()
        macd = ema_fast - ema_slow
        return macd
    
    def _calculate_bollinger_bands(self, prices: pd.Series, period: int = 20, std: int = 2):
        """Calcula Bandas de Bollinger"""
        sma = prices.rolling(period).mean()
        std_dev = prices.rolling(period).std()
        upper_band = sma + (std_dev * std)
        lower_band = sma - (std_dev * std)
        return upper_band, lower_band
    
    def _get_current_market_data(self, symbol: str) -> Dict[str, any]:
        """
        Obtém dados atuais do mercado (simulado)
        """
        # Em produção, isso viria de APIs reais
        return {
            "symbol": symbol,
            "timestamp": datetime.now().isoformat(),
            "open": 1.1000,
            "high": 1.1020,
            "low": 1.0980,
            "close": 1.1005,
            "volume": 5000,
            "rsi": 55.0,
            "macd": 0.0001
        }
    
    def get_model_status(self) -> Dict[str, any]:
        """
        Retorna status dos modelos
        """
        return {
            "is_trained": self.is_trained,
            "models_loaded": list(self.models.keys()),
            "last_training": self.last_training.isoformat() if self.last_training else None,
            "performance": self.model_performance,
            "supported_pairs": self.major_pairs
        }
