# 🚀 SOPHITREND - Estratégias de Trading Avançadas
# RSI, MACD, Bollinger Bands, Stochastic, Williams %R

import numpy as np
import pandas as pd
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from enum import Enum
import logging

logger = logging.getLogger(__name__)

class SignalType(Enum):
    BUY = "BUY"
    SELL = "SELL"
    HOLD = "HOLD"
    STRONG_BUY = "STRONG_BUY"
    STRONG_SELL = "STRONG_SELL"

class SignalStrength(Enum):
    WEAK = "WEAK"
    MODERATE = "MODERATE"
    STRONG = "STRONG"
    VERY_STRONG = "VERY_STRONG"

@dataclass
class TradingSignal:
    symbol: str
    signal_type: SignalType
    strength: SignalStrength
    confidence: float  # 0-100
    price: float
    timestamp: str
    strategy: str
    indicators: Dict[str, float]
    reasoning: str
    stop_loss: Optional[float] = None
    take_profit: Optional[float] = None
    risk_reward_ratio: Optional[float] = None

class AdvancedTradingStrategies:
    def __init__(self):
        self.strategies = {
            'rsi_strategy': self.rsi_strategy,
            'macd_strategy': self.macd_strategy,
            'bollinger_strategy': self.bollinger_strategy
        }
    
    def calculate_rsi(self, prices: List[float], period: int = 14) -> float:
        """Calcula RSI (Relative Strength Index)"""
        if len(prices) < period + 1:
            return 50.0
        
        deltas = np.diff(prices)
        gains = np.where(deltas > 0, deltas, 0)
        losses = np.where(deltas < 0, -deltas, 0)
        
        avg_gain = np.mean(gains[-period:])
        avg_loss = np.mean(losses[-period:])
        
        if avg_loss == 0:
            return 100.0
        
        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))
        
        return rsi
    
    def calculate_macd(self, prices: List[float], fast: int = 12, slow: int = 26, signal: int = 9) -> Tuple[float, float, float]:
        """Calcula MACD (Moving Average Convergence Divergence)"""
        if len(prices) < slow:
            return 0.0, 0.0, 0.0
        
        prices_array = np.array(prices)
        
        # EMAs
        ema_fast = self._calculate_ema(prices_array, fast)
        ema_slow = self._calculate_ema(prices_array, slow)
        
        macd_line = ema_fast - ema_slow
        
        # MACD Signal (EMA do MACD)
        macd_values = []
        for i in range(slow, len(prices)):
            ema_f = self._calculate_ema(prices_array[:i+1], fast)
            ema_s = self._calculate_ema(prices_array[:i+1], slow)
            macd_values.append(ema_f - ema_s)
        
        if len(macd_values) >= signal:
            macd_signal = self._calculate_ema(np.array(macd_values), signal)
        else:
            macd_signal = macd_line
        
        macd_histogram = macd_line - macd_signal
        
        return macd_line, macd_signal, macd_histogram
    
    def calculate_bollinger_bands(self, prices: List[float], period: int = 20, std_dev: float = 2.0) -> Tuple[float, float, float]:
        """Calcula Bollinger Bands"""
        if len(prices) < period:
            return 0.0, 0.0, 0.0
        
        recent_prices = prices[-period:]
        sma = np.mean(recent_prices)
        std = np.std(recent_prices)
        
        upper_band = sma + (std_dev * std)
        lower_band = sma - (std_dev * std)
        
        return upper_band, sma, lower_band
    
    def _calculate_ema(self, prices: np.ndarray, period: int) -> float:
        """Calcula EMA (Exponential Moving Average)"""
        if len(prices) < period:
            return prices[-1] if len(prices) > 0 else 0.0
        
        multiplier = 2 / (period + 1)
        ema = prices[0]
        
        for price in prices[1:]:
            ema = (price * multiplier) + (ema * (1 - multiplier))
        
        return ema
    
    def rsi_strategy(self, prices: List[float], rsi: float) -> TradingSignal:
        """Estratégia baseada em RSI"""
        signal_type = SignalType.HOLD
        strength = SignalStrength.WEAK
        confidence = 50.0
        reasoning = ""
        
        if rsi <= 30:
            signal_type = SignalType.BUY
            if rsi <= 20:
                signal_type = SignalType.STRONG_BUY
                strength = SignalStrength.VERY_STRONG
                confidence = 85.0
                reasoning = f"RSI extremamente sobrevendido ({rsi:.1f}) - Oportunidade de compra forte"
            else:
                strength = SignalStrength.STRONG
                confidence = 75.0
                reasoning = f"RSI sobrevendido ({rsi:.1f}) - Possível reversão de alta"
        
        elif rsi >= 70:
            signal_type = SignalType.SELL
            if rsi >= 80:
                signal_type = SignalType.STRONG_SELL
                strength = SignalStrength.VERY_STRONG
                confidence = 85.0
                reasoning = f"RSI extremamente sobrecomprado ({rsi:.1f}) - Oportunidade de venda forte"
            else:
                strength = SignalStrength.STRONG
                confidence = 75.0
                reasoning = f"RSI sobrecomprado ({rsi:.1f}) - Possível reversão de baixa"
        
        else:
            reasoning = f"RSI neutro ({rsi:.1f}) - Mercado em equilíbrio"
        
        return TradingSignal(
            symbol="FOREX_PAIR",
            signal_type=signal_type,
            strength=strength,
            confidence=confidence,
            price=prices[-1] if prices else 0.0,
            timestamp=pd.Timestamp.now().isoformat(),
            strategy="RSI Strategy",
            indicators={"rsi": rsi},
            reasoning=reasoning
        )
    
    def macd_strategy(self, prices: List[float], macd_line: float, macd_signal: float, macd_histogram: float) -> TradingSignal:
        """Estratégia baseada em MACD"""
        signal_type = SignalType.HOLD
        strength = SignalStrength.WEAK
        confidence = 50.0
        reasoning = ""
        
        # Sinal de compra: MACD cruza acima da linha de sinal
        if macd_line > macd_signal and macd_histogram > 0:
            if macd_histogram > abs(macd_line - macd_signal) * 0.5:
                signal_type = SignalType.STRONG_BUY
                strength = SignalStrength.VERY_STRONG
                confidence = 80.0
                reasoning = "MACD forte acima da linha de sinal com histograma crescente"
            else:
                signal_type = SignalType.BUY
                strength = SignalStrength.MODERATE
                confidence = 65.0
                reasoning = "MACD cruzou acima da linha de sinal"
        
        # Sinal de venda: MACD cruza abaixo da linha de sinal
        elif macd_line < macd_signal and macd_histogram < 0:
            if abs(macd_histogram) > abs(macd_line - macd_signal) * 0.5:
                signal_type = SignalType.STRONG_SELL
                strength = SignalStrength.VERY_STRONG
                confidence = 80.0
                reasoning = "MACD forte abaixo da linha de sinal com histograma decrescente"
            else:
                signal_type = SignalType.SELL
                strength = SignalStrength.MODERATE
                confidence = 65.0
                reasoning = "MACD cruzou abaixo da linha de sinal"
        
        else:
            reasoning = "MACD neutro - Aguardando sinal claro"
        
        return TradingSignal(
            symbol="FOREX_PAIR",
            signal_type=signal_type,
            strength=strength,
            confidence=confidence,
            price=prices[-1] if prices else 0.0,
            timestamp=pd.Timestamp.now().isoformat(),
            strategy="MACD Strategy",
            indicators={
                "macd_line": macd_line,
                "macd_signal": macd_signal,
                "macd_histogram": macd_histogram
            },
            reasoning=reasoning
        )
    
    def bollinger_strategy(self, prices: List[float], current_price: float, upper_band: float, middle_band: float, lower_band: float) -> TradingSignal:
        """Estratégia baseada em Bollinger Bands"""
        signal_type = SignalType.HOLD
        strength = SignalStrength.WEAK
        confidence = 50.0
        reasoning = ""
        
        # Calcula posição relativa do preço
        band_width = upper_band - lower_band
        if band_width == 0:
            reasoning = "Bollinger Bands muito estreitas - Mercado em consolidação"
            return TradingSignal(
                symbol="FOREX_PAIR",
                signal_type=signal_type,
                strength=strength,
                confidence=confidence,
                price=current_price,
                timestamp=pd.Timestamp.now().isoformat(),
                strategy="Bollinger Bands Strategy",
                indicators={
                    "upper_band": upper_band,
                    "middle_band": middle_band,
                    "lower_band": lower_band
                },
                reasoning=reasoning
            )
        
        position = (current_price - lower_band) / band_width
        
        # Sinal de compra: preço próximo à banda inferior
        if position <= 0.2:
            if position <= 0.1:
                signal_type = SignalType.STRONG_BUY
                strength = SignalStrength.VERY_STRONG
                confidence = 85.0
                reasoning = f"Preço extremamente próximo à banda inferior ({position:.1%}) - Reversão provável"
            else:
                signal_type = SignalType.BUY
                strength = SignalStrength.STRONG
                confidence = 75.0
                reasoning = f"Preço próximo à banda inferior ({position:.1%}) - Possível suporte"
        
        # Sinal de venda: preço próximo à banda superior
        elif position >= 0.8:
            if position >= 0.9:
                signal_type = SignalType.STRONG_SELL
                strength = SignalStrength.VERY_STRONG
                confidence = 85.0
                reasoning = f"Preço extremamente próximo à banda superior ({position:.1%}) - Reversão provável"
            else:
                signal_type = SignalType.SELL
                strength = SignalStrength.STRONG
                confidence = 75.0
                reasoning = f"Preço próximo à banda superior ({position:.1%}) - Possível resistência"
        
        else:
            reasoning = f"Preço em posição neutra ({position:.1%}) - Aguardando toque nas bandas"
        
        return TradingSignal(
            symbol="FOREX_PAIR",
            signal_type=signal_type,
            strength=strength,
            confidence=confidence,
            price=current_price,
            timestamp=pd.Timestamp.now().isoformat(),
            strategy="Bollinger Bands Strategy",
            indicators={
                "upper_band": upper_band,
                "middle_band": middle_band,
                "lower_band": lower_band,
                "position": position
            },
            reasoning=reasoning
        )
    
    def analyze_all_strategies(self, prices: List[float], highs: List[float], lows: List[float]) -> Dict[str, TradingSignal]:
        """Executa todas as estratégias disponíveis"""
        if len(prices) < 20:
            logger.warning("Dados insuficientes para análise completa")
            return {}
        
        signals = {}
        
        try:
            # RSI
            rsi = self.calculate_rsi(prices)
            signals['rsi'] = self.rsi_strategy(prices, rsi)
            
            # MACD
            macd_line, macd_signal, macd_histogram = self.calculate_macd(prices)
            signals['macd'] = self.macd_strategy(prices, macd_line, macd_signal, macd_histogram)
            
            # Bollinger Bands
            upper_band, middle_band, lower_band = self.calculate_bollinger_bands(prices)
            signals['bollinger'] = self.bollinger_strategy(prices, prices[-1], upper_band, middle_band, lower_band)
            
        except Exception as e:
            logger.error(f"Erro ao executar estratégias: {e}")
        
        return signals
    
    def get_consensus_signal(self, signals: Dict[str, TradingSignal]) -> TradingSignal:
        """Calcula sinal de consenso baseado em todas as estratégias"""
        if not signals:
            return TradingSignal(
                symbol="FOREX_PAIR",
                signal_type=SignalType.HOLD,
                strength=SignalStrength.WEAK,
                confidence=0.0,
                price=0.0,
                timestamp=pd.Timestamp.now().isoformat(),
                strategy="Consensus",
                indicators={},
                reasoning="Nenhuma estratégia disponível"
            )
        
        # Conta votos
        buy_votes = 0
        sell_votes = 0
        hold_votes = 0
        total_confidence = 0.0
        
        for signal in signals.values():
            if signal.signal_type in [SignalType.BUY, SignalType.STRONG_BUY]:
                buy_votes += 1
                total_confidence += signal.confidence
            elif signal.signal_type in [SignalType.SELL, SignalType.STRONG_SELL]:
                sell_votes += 1
                total_confidence += signal.confidence
            else:
                hold_votes += 1
        
        # Determina sinal de consenso
        if buy_votes > sell_votes and buy_votes > hold_votes:
            signal_type = SignalType.BUY if buy_votes < 3 else SignalType.STRONG_BUY
            strength = SignalStrength.MODERATE if buy_votes < 3 else SignalStrength.STRONG
        elif sell_votes > buy_votes and sell_votes > hold_votes:
            signal_type = SignalType.SELL if sell_votes < 3 else SignalType.STRONG_SELL
            strength = SignalStrength.MODERATE if sell_votes < 3 else SignalStrength.STRONG
        else:
            signal_type = SignalType.HOLD
            strength = SignalStrength.WEAK
        
        # Calcula confiança média
        avg_confidence = total_confidence / len(signals) if signals else 0.0
        
        reasoning = f"Consenso: {buy_votes} compra, {sell_votes} venda, {hold_votes} neutro"
        
        return TradingSignal(
            symbol="FOREX_PAIR",
            signal_type=signal_type,
            strength=strength,
            confidence=avg_confidence,
            price=0.0,  # Será definido pelo caller
            timestamp=pd.Timestamp.now().isoformat(),
            strategy="Consensus Analysis",
            indicators={
                "buy_votes": buy_votes,
                "sell_votes": sell_votes,
                "hold_votes": hold_votes,
                "total_strategies": len(signals)
            },
            reasoning=reasoning
        )

# Função de teste
def test_trading_strategies():
    """Testa as estratégias de trading"""
    print("🧪 Testando Estratégias de Trading...")
    
    strategies = AdvancedTradingStrategies()
    
    # Dados simulados
    prices = [1.1000 + i * 0.0001 for i in range(50)]
    highs = [p + 0.0002 for p in prices]
    lows = [p - 0.0002 for p in prices]
    
    # Testa estratégias individuais
    print("\n📊 RSI Strategy:")
    rsi = strategies.calculate_rsi(prices)
    signal = strategies.rsi_strategy(prices, rsi)
    print(f"  RSI: {rsi:.2f}")
    print(f"  Sinal: {signal.signal_type.value}")
    print(f"  Força: {signal.strength.value}")
    print(f"  Confiança: {signal.confidence:.1f}%")
    print(f"  Razão: {signal.reasoning}")
    
    print("\n📊 MACD Strategy:")
    macd_line, macd_signal, macd_histogram = strategies.calculate_macd(prices)
    signal = strategies.macd_strategy(prices, macd_line, macd_signal, macd_histogram)
    print(f"  MACD: {macd_line:.6f}")
    print(f"  Signal: {macd_signal:.6f}")
    print(f"  Histogram: {macd_histogram:.6f}")
    print(f"  Sinal: {signal.signal_type.value}")
    print(f"  Razão: {signal.reasoning}")
    
    # Testa análise completa
    print("\n🎯 Análise Completa:")
    all_signals = strategies.analyze_all_strategies(prices, highs, lows)
    consensus = strategies.get_consensus_signal(all_signals)
    
    print(f"  Estratégias executadas: {len(all_signals)}")
    print(f"  Sinal de consenso: {consensus.signal_type.value}")
    print(f"  Força: {consensus.strength.value}")
    print(f"  Confiança: {consensus.confidence:.1f}%")
    print(f"  Razão: {consensus.reasoning}")
    
    print("\n🎉 Teste concluído!")

if __name__ == "__main__":
    test_trading_strategies()
