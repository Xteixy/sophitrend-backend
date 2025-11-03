"""
📈 Serviço de Dados de Mercado para SOPHITREND
Integração com APIs gratuitas para dados forex em tempo real
"""

import asyncio
import aiohttp
import logging
from datetime import datetime, timedelta
from typing import Dict, Optional, List
import json
import time
from dataclasses import dataclass

logger = logging.getLogger(__name__)

@dataclass
class MarketData:
    """Estrutura para dados de mercado"""
    symbol: str
    timestamp: datetime
    open: float
    high: float
    low: float
    close: float
    volume: Optional[float]
    change: float
    change_percent: float

class MarketDataService:
    """
    Serviço para obtenção de dados de mercado forex
    Utiliza múltiplas APIs gratuitas para redundância
    """
    
    def __init__(self):
        self.session: Optional[aiohttp.ClientSession] = None
        self.cache = {}
        self.cache_ttl = 60  # 1 minuto
        
        # APIs gratuitas para forex
        self.apis = {
            "alpha_vantage": {
                "base_url": "https://www.alphavantage.co/query",
                "api_key": "demo",  # Use sua chave real
                "rate_limit": 5,  # 5 requests por minuto
                "last_request": 0
            },
            "yahoo_finance": {
                "base_url": "https://query1.finance.yahoo.com/v8/finance/chart",
                "rate_limit": 100,  # 100 requests por minuto
                "last_request": 0
            },
            "frankfurter": {
                "base_url": "https://api.frankfurter.app",
                "rate_limit": 1000,  # 1000 requests por minuto
                "last_request": 0
            }
        }
        
        # Pares major com seus símbolos
        self.forex_pairs = {
            "EURUSD": {"yahoo": "EURUSD=X", "alpha": "EUR/USD"},
            "GBPUSD": {"yahoo": "GBPUSD=X", "alpha": "GBP/USD"},
            "USDJPY": {"yahoo": "USDJPY=X", "alpha": "USD/JPY"},
            "USDCHF": {"yahoo": "USDCHF=X", "alpha": "USD/CHF"},
            "AUDUSD": {"yahoo": "AUDUSD=X", "alpha": "AUD/USD"},
            "USDCAD": {"yahoo": "USDCAD=X", "alpha": "USD/CAD"},
            "NZDUSD": {"yahoo": "NZDUSD=X", "alpha": "NZD/USD"}
        }
    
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
    
    def _check_rate_limit(self, api_name: str) -> bool:
        """Verifica se pode fazer request para a API"""
        api = self.apis[api_name]
        current_time = time.time()
        
        if current_time - api["last_request"] < (60 / api["rate_limit"]):
            return False
        
        api["last_request"] = current_time
        return True
    
    async def get_market_data(self, symbol: str) -> Optional[Dict]:
        """Obtém dados de mercado para um par específico"""
        try:
            await self.initialize()
            
            # Verifica cache
            cache_key = f"{symbol}_{datetime.now().strftime('%Y%m%d_%H%M')}"
            if cache_key in self.cache:
                return self.cache[cache_key]
            
            # Tenta diferentes APIs
            data = None
            
            # 1. Tenta Yahoo Finance (mais confiável)
            if self._check_rate_limit("yahoo_finance"):
                data = await self._get_yahoo_data(symbol)
            
            # 2. Se falhar, tenta Alpha Vantage
            if not data and self._check_rate_limit("alpha_vantage"):
                data = await self._get_alpha_vantage_data(symbol)
            
            # 3. Última opção: Frankfurter
            if not data and self._check_rate_limit("frankfurter"):
                data = await self._get_frankfurter_data(symbol)
            
            if data:
                # Adiciona ao cache
                self.cache[cache_key] = data
                
                # Limpa cache antigo
                self._cleanup_cache()
                
                return data
            
            logger.warning(f"Não foi possível obter dados para {symbol}")
            return None
            
        except Exception as e:
            logger.error(f"Erro ao obter dados de mercado para {symbol}: {e}")
            return None
    
    async def _get_yahoo_data(self, symbol: str) -> Optional[Dict]:
        """Obtém dados do Yahoo Finance"""
        try:
            if symbol not in self.forex_pairs:
                return None
            
            yahoo_symbol = self.forex_pairs[symbol]["yahoo"]
            url = f"{self.apis['yahoo_finance']['base_url']}/{yahoo_symbol}"
            
            params = {
                "interval": "1m",
                "range": "1d",
                "includePrePost": "false"
            }
            
            async with self.session.get(url, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    
                    if "chart" in data and "result" in data["chart"]:
                        result = data["chart"]["result"][0]
                        
                        if "timestamp" in result and "indicators" in result:
                            timestamps = result["timestamp"]
                            quotes = result["indicators"]["quote"][0]
                            
                            if timestamps and quotes["open"]:
                                latest_idx = -1
                                
                                # Pega dados mais recentes
                                open_price = quotes["open"][latest_idx]
                                high_price = quotes["high"][latest_idx]
                                low_price = quotes["low"][latest_idx]
                                close_price = quotes["close"][latest_idx]
                                volume = quotes["volume"][latest_idx] if quotes["volume"] else None
                                
                                # Calcula variação
                                prev_close = quotes["close"][latest_idx - 1] if len(quotes["close"]) > 1 and quotes["close"][latest_idx - 1] is not None else open_price
                                change = close_price - prev_close if prev_close is not None else 0
                                change_percent = (change / prev_close) * 100 if prev_close and prev_close != 0 else 0
                                
                                return {
                                    "symbol": symbol,
                                    "timestamp": datetime.fromtimestamp(timestamps[latest_idx]),
                                    "open": round(open_price, 5),
                                    "high": round(high_price, 5),
                                    "low": round(low_price, 5),
                                    "close": round(close_price, 5),
                                    "volume": volume,
                                    "change": round(change, 5),
                                    "change_percent": round(change_percent, 4)
                                }
            
            return None
            
        except Exception as e:
            logger.error(f"Erro ao obter dados do Yahoo Finance para {symbol}: {e}")
            return None
    
    async def _get_alpha_vantage_data(self, symbol: str) -> Optional[Dict]:
        """Obtém dados do Alpha Vantage"""
        try:
            if symbol not in self.forex_pairs:
                return None
            
            alpha_symbol = self.forex_pairs[symbol]["alpha"]
            url = self.apis["alpha_vantage"]["base_url"]
            
            params = {
                "function": "CURRENCY_EXCHANGE_RATE",
                "from_currency": alpha_symbol[:3],
                "to_currency": alpha_symbol[4:],
                "apikey": self.apis["alpha_vantage"]["api_key"]
            }
            
            async with self.session.get(url, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    
                    if "Realtime Currency Exchange Rate" in data:
                        rate_data = data["Realtime Currency Exchange Rate"]
                        
                        current_price = float(rate_data["5. Exchange Rate"])
                        try:
                            timestamp = datetime.strptime(
                                f"{rate_data['6. Last Refreshed']} {rate_data['7. Time Zone']}", 
                                "%Y-%m-%d %H:%M:%S %Z"
                            )
                        except:
                            timestamp = datetime.now()
                        
                        return {
                            "symbol": symbol,
                            "timestamp": timestamp,
                            "open": current_price,  # Alpha Vantage só fornece preço atual
                            "high": current_price,
                            "low": current_price,
                            "close": current_price,
                            "volume": None,
                            "change": 0.0,
                            "change_percent": 0.0
                        }
            
            return None
            
        except Exception as e:
            logger.error(f"Erro ao obter dados do Alpha Vantage para {symbol}: {e}")
            return None
    
    async def _get_frankfurter_data(self, symbol: str) -> Optional[Dict]:
        """Obtém dados do Frankfurter (última opção)"""
        try:
            if symbol not in self.forex_pairs:
                return None
            
            # Frankfurter usa formato EUR/USD
            from_currency = symbol[:3]
            to_currency = symbol[3:]
            
            url = f"{self.apis['frankfurter']['base_url']}/latest"
            params = {"from": from_currency, "to": to_currency}
            
            async with self.session.get(url, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    
                    if "rates" in data and to_currency in data["rates"]:
                        current_price = data["rates"][to_currency]
                        try:
                            timestamp = datetime.fromisoformat(data["date"])
                        except:
                            timestamp = datetime.now()
                        
                        return {
                            "symbol": symbol,
                            "timestamp": timestamp,
                            "open": current_price,
                            "high": current_price,
                            "low": current_price,
                            "close": current_price,
                            "volume": None,
                            "change": 0.0,
                            "change_percent": 0.0
                        }
            
            return None
            
        except Exception as e:
            logger.error(f"Erro ao obter dados do Frankfurter para {symbol}: {e}")
            return None
    
    async def get_all_major_pairs_data(self) -> Dict[str, Dict]:
        """Obtém dados de todos os pares major simultaneamente"""
        try:
            tasks = [self.get_market_data(pair) for pair in self.forex_pairs.keys()]
            results = await asyncio.gather(*tasks, return_exceptions=True)
            
            # Filtra resultados válidos
            valid_results = {}
            for i, result in enumerate(results):
                if isinstance(result, dict):
                    pair = list(self.forex_pairs.keys())[i]
                    valid_results[pair] = result
            
            return valid_results
            
        except Exception as e:
            logger.error(f"Erro ao obter dados de todos os pares: {e}")
            return {}
    
    def _cleanup_cache(self):
        """Limpa cache antigo"""
        current_time = datetime.now()
        keys_to_remove = []
        
        for key in self.cache.keys():
            try:
                # Extrai timestamp do cache key
                timestamp_str = key.split("_")[-2] + "_" + key.split("_")[-1]
                cache_time = datetime.strptime(timestamp_str, "%Y%m%d_%H%M")
                
                if (current_time - cache_time).total_seconds() > (self.cache_ttl * 60):
                    keys_to_remove.append(key)
            except:
                keys_to_remove.append(key)
        
        for key in keys_to_remove:
            del self.cache[key]
    
    async def get_market_summary(self) -> Dict:
        """Obtém resumo geral do mercado"""
        try:
            all_data = await self.get_all_major_pairs_data()
            
            if not all_data:
                return {"error": "Dados não disponíveis"}
            
            # Calcula estatísticas gerais
            total_pairs = len(all_data)
            positive_changes = sum(1 for data in all_data.values() if data["change"] > 0)
            negative_changes = sum(1 for data in all_data.values() if data["change"] < 0)
            
            # Calcula volatilidade média
            volatility_sum = sum(abs(data["change_percent"]) for data in all_data.values())
            avg_volatility = volatility_sum / total_pairs if total_pairs > 0 else 0
            
            # Encontra pares com maior movimento
            sorted_pairs = sorted(all_data.items(), key=lambda x: abs(x[1]["change_percent"]), reverse=True)
            top_movers = sorted_pairs[:3]
            
            return {
                "timestamp": datetime.now().isoformat(),
                "total_pairs": total_pairs,
                "market_sentiment": "BULLISH" if positive_changes > negative_changes else "BEARISH",
                "positive_moves": positive_changes,
                "negative_moves": negative_changes,
                "average_volatility": round(avg_volatility, 4),
                "top_movers": [
                    {
                        "symbol": pair,
                        "change_percent": data["change_percent"],
                        "current_price": data["close"]
                    }
                    for pair, data in top_movers
                ]
            }
            
        except Exception as e:
            logger.error(f"Erro ao obter resumo do mercado: {e}")
            return {"error": str(e)}

# Função de teste
async def test_market_service():
    """Testa o serviço de mercado"""
    async with MarketDataService() as service:
        # Testa um par específico
        data = await service.get_market_data("EURUSD")
        print("Dados EURUSD:", data)
        
        # Testa resumo do mercado
        summary = await service.get_market_summary()
        print("Resumo do mercado:", summary)

if __name__ == "__main__":
    asyncio.run(test_market_service())
