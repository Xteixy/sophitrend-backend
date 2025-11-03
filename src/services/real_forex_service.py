# 🚀 SOPHITREND - Serviço de APIs Reais de Forex
# APIs: Alpha Vantage, OANDA, FXCM, Yahoo Finance

import asyncio
import aiohttp
import logging
import os
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
import json
import time
from dataclasses import dataclass

# Configuração de logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class ForexData:
    symbol: str
    timestamp: datetime
    open: float
    high: float
    low: float
    close: float
    volume: Optional[float]
    change: float
    change_percent: float
    source: str

@dataclass
class TechnicalIndicators:
    rsi: float
    macd: float
    macd_signal: float
    macd_histogram: float
    bollinger_upper: float
    bollinger_middle: float
    bollinger_lower: float
    sma_20: float
    sma_50: float
    ema_12: float
    ema_26: float

class RealForexService:
    def __init__(self):
        # API Keys (configurar em variáveis de ambiente)
        self.alpha_vantage_key = os.getenv('ALPHA_VANTAGE_API_KEY', 'demo')
        self.oanda_token = os.getenv('OANDA_API_TOKEN', '')
        self.oanda_account_id = os.getenv('OANDA_ACCOUNT_ID', '')
        self.fxcm_token = os.getenv('FXCM_API_TOKEN', '')
        
        # Rate limiting
        self.alpha_vantage_calls = 0
        self.alpha_vantage_limit = 500  # Free tier: 500 calls/day
        self.last_alpha_vantage_reset = datetime.now()
        
        # Cache para evitar chamadas desnecessárias
        self.cache = {}
        self.cache_ttl = 300  # 5 minutos
        
        # Headers padrão
        self.headers = {
            'User-Agent': 'SophitrendAI/1.0 (Forex Trading Bot)',
            'Accept': 'application/json'
        }
        
        # Pares Forex principais
        self.major_pairs = [
            'EUR/USD', 'GBP/USD', 'USD/JPY', 'USD/CHF',
            'AUD/USD', 'USD/CAD', 'NZD/USD', 'EUR/GBP',
            'EUR/JPY', 'GBP/JPY', 'CHF/JPY', 'EUR/CHF'
        ]
        
        # Sessão HTTP assíncrona
        self.session = None
    
    async def __aenter__(self):
        self.session = aiohttp.ClientSession(headers=self.headers)
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
    
    async def get_session(self):
        if not self.session:
            self.session = aiohttp.ClientSession(headers=self.headers)
        return self.session
    
    def _check_alpha_vantage_limit(self):
        """Verifica limite de chamadas da Alpha Vantage"""
        now = datetime.now()
        
        # Reset diário
        if now.date() > self.last_alpha_vantage_reset.date():
            self.alpha_vantage_calls = 0
            self.last_alpha_vantage_reset = now
        
        if self.alpha_vantage_calls >= self.alpha_vantage_limit:
            raise Exception("Limite diário da Alpha Vantage atingido (500 calls)")
        
        self.alpha_vantage_calls += 1
    
    async def get_alpha_vantage_forex(self, symbol: str, interval: str = '5min') -> Optional[ForexData]:
        """Obtém dados Forex da Alpha Vantage"""
        try:
            self._check_alpha_vantage_limit()
            
            # Converte símbolo para formato Alpha Vantage
            from_currency, to_currency = symbol.split('/')
            
            url = f"https://www.alphavantage.co/query"
            params = {
                'function': 'FX_INTRADAY',
                'from_symbol': from_currency,
                'to_symbol': to_currency,
                'interval': interval,
                'apikey': self.alpha_vantage_key,
                'outputsize': 'compact'
            }
            
            session = await self.get_session()
            async with session.get(url, params=params) as response:
                if response.status != 200:
                    logger.warning(f"Alpha Vantage error: {response.status}")
                    return None
                
                data = await response.json()
                
                if 'Error Message' in data:
                    logger.error(f"Alpha Vantage error: {data['Error Message']}")
                    return None
                
                if 'Note' in data:
                    logger.warning(f"Alpha Vantage rate limit: {data['Note']}")
                    return None
                
                # Processa dados
                time_series = data.get('Time Series FX (5min)', {})
                if not time_series:
                    return None
                
                # Pega dados mais recentes
                latest_time = max(time_series.keys())
                latest_data = time_series[latest_time]
                
                # Pega dados anteriores para calcular mudança
                times = sorted(time_series.keys())
                if len(times) >= 2:
                    prev_data = time_series[times[-2]]
                    prev_close = float(prev_data['4. close'])
                else:
                    prev_close = float(latest_data['4. close'])
                
                current_close = float(latest_data['4. close'])
                change = current_close - prev_close
                change_percent = (change / prev_close) * 100
                
                return ForexData(
                    symbol=symbol,
                    timestamp=datetime.strptime(latest_time, '%Y-%m-%d %H:%M:%S'),
                    open=float(latest_data['1. open']),
                    high=float(latest_data['2. high']),
                    low=float(latest_data['3. low']),
                    close=current_close,
                    volume=None,  # Alpha Vantage não fornece volume para Forex
                    change=change,
                    change_percent=change_percent,
                    source='Alpha Vantage'
                )
                
        except Exception as e:
            logger.error(f"Erro Alpha Vantage para {symbol}: {e}")
            return None
    
    async def get_yahoo_finance_forex(self, symbol: str) -> Optional[ForexData]:
        """Obtém dados Forex do Yahoo Finance (fallback)"""
        try:
            # Converte símbolo para formato Yahoo
            yahoo_symbol = symbol.replace('/', '') + '=X'
            
            url = f"https://query1.finance.yahoo.com/v8/finance/chart/{yahoo_symbol}"
            params = {
                'interval': '5m',
                'range': '1d'
            }
            
            session = await self.get_session()
            async with session.get(url, params=params) as response:
                if response.status != 200:
                    return None
                
                data = await response.json()
                chart = data.get('chart', {})
                result = chart.get('result', [{}])[0]
                
                if not result:
                    return None
                
                meta = result.get('meta', {})
                timestamp = meta.get('regularMarketTime', int(time.time()))
                current_price = meta.get('regularMarketPrice', 0)
                prev_close = meta.get('previousClose', current_price)
                
                change = current_price - prev_close
                change_percent = (change / prev_close) * 100 if prev_close else 0
                
                return ForexData(
                    symbol=symbol,
                    timestamp=datetime.fromtimestamp(timestamp),
                    open=prev_close,  # Yahoo não fornece open para intervalos curtos
                    high=current_price,
                    low=current_price,
                    close=current_price,
                    volume=None,
                    change=change,
                    change_percent=change_percent,
                    source='Yahoo Finance'
                )
                
        except Exception as e:
            logger.error(f"Erro Yahoo Finance para {symbol}: {e}")
            return None
    
    async def get_forex_data(self, symbol: str, source: str = 'auto') -> Optional[ForexData]:
        """Obtém dados Forex da fonte especificada ou automaticamente"""
        cache_key = f"{symbol}_{source}_{datetime.now().strftime('%Y%m%d_%H%M')}"
        
        # Verifica cache
        if cache_key in self.cache:
            cached_data, timestamp = self.cache[cache_key]
            if (datetime.now() - timestamp).seconds < self.cache_ttl:
                return cached_data
        
        try:
            if source == 'alpha_vantage' or (source == 'auto' and self.alpha_vantage_key != 'demo'):
                data = await self.get_alpha_vantage_forex(symbol)
                if data:
                    self.cache[cache_key] = (data, datetime.now())
                    return data
            
            # Fallback para Yahoo Finance
            data = await self.get_yahoo_finance_forex(symbol)
            if data:
                self.cache[cache_key] = (data, datetime.now())
                return data
            
            return None
            
        except Exception as e:
            logger.error(f"Erro ao obter dados para {symbol}: {e}")
            return None
    
    async def get_all_major_pairs(self) -> Dict[str, ForexData]:
        """Obtém dados de todos os pares principais"""
        tasks = []
        for pair in self.major_pairs:
            tasks.append(self.get_forex_data(pair))
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        forex_data = {}
        for i, result in enumerate(results):
            if isinstance(result, ForexData):
                forex_data[self.major_pairs[i]] = result
            else:
                logger.warning(f"Erro ao obter {self.major_pairs[i]}: {result}")
        
        return forex_data
    
    def get_api_status(self) -> Dict[str, bool]:
        """Retorna status das APIs configuradas"""
        return {
            'alpha_vantage': self.alpha_vantage_key != 'demo',
            'oanda': bool(self.oanda_token and self.oanda_account_id),
            'fxcm': bool(self.fxcm_token),
            'yahoo_finance': True,  # Sempre disponível
            'alpha_vantage_calls_remaining': self.alpha_vantage_limit - self.alpha_vantage_calls
        }

# Função de teste
async def test_real_forex_service():
    """Testa o serviço de Forex real"""
    async with RealForexService() as service:
        print("🔍 Testando APIs de Forex reais...")
        
        # Testa Alpha Vantage
        print("\n📊 Alpha Vantage:")
        data = await service.get_forex_data('EUR/USD', 'alpha_vantage')
        if data:
            print(f"✅ EUR/USD: {data.close:.5f} ({data.change_percent:+.2f}%)")
        else:
            print("❌ Falha na Alpha Vantage")
        
        # Testa Yahoo Finance (fallback)
        print("\n📊 Yahoo Finance:")
        data = await service.get_forex_data('GBP/USD', 'yahoo_finance')
        if data:
            print(f"✅ GBP/USD: {data.close:.5f} ({data.change_percent:+.2f}%)")
        else:
            print("❌ Falha no Yahoo Finance")
        
        # Status das APIs
        print("\n🔧 Status das APIs:")
        status = service.get_api_status()
        for api, available in status.items():
            print(f"  {api}: {'✅' if available else '❌'}")
        
        print("\n🎉 Teste concluído!")

if __name__ == "__main__":
    asyncio.run(test_real_forex_service())
