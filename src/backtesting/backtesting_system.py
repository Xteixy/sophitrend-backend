# 🚀 SOPHITREND - Sistema de Backtesting
# Validação de estratégias de trading com dados históricos

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional, Callable
from dataclasses import dataclass
from datetime import datetime, timedelta
import logging
import json
from pathlib import Path

from src.strategies.trading_strategies import TradingSignal, SignalType, AdvancedTradingStrategies

logger = logging.getLogger(__name__)

@dataclass
class Trade:
    symbol: str
    entry_time: datetime
    exit_time: Optional[datetime]
    entry_price: float
    exit_price: Optional[float]
    position_type: str  # 'LONG' or 'SHORT'
    size: float
    pnl: Optional[float] = None
    pnl_percent: Optional[float] = None
    stop_loss: Optional[float] = None
    take_profit: Optional[float] = None
    exit_reason: Optional[str] = None
    strategy: str = ""

@dataclass
class BacktestResult:
    total_trades: int
    winning_trades: int
    losing_trades: int
    win_rate: float
    total_pnl: float
    total_pnl_percent: float
    max_drawdown: float
    max_drawdown_percent: float
    sharpe_ratio: float
    profit_factor: float
    avg_win: float
    avg_loss: float
    avg_trade: float
    best_trade: float
    worst_trade: float
    total_return: float
    annualized_return: float
    volatility: float
    trades: List[Trade]
    equity_curve: List[Tuple[datetime, float]]
    drawdown_curve: List[Tuple[datetime, float]]

class BacktestingSystem:
    def __init__(self, initial_capital: float = 10000.0, commission: float = 0.001):
        self.initial_capital = initial_capital
        self.commission = commission
        self.strategies = AdvancedTradingStrategies()
        
        # Estado do backtest
        self.current_capital = initial_capital
        self.positions: Dict[str, Trade] = {}
        self.trades: List[Trade] = []
        self.equity_curve: List[Tuple[datetime, float]] = []
        self.drawdown_curve: List[Tuple[datetime, float]] = []
        
        # Configurações
        self.position_sizing = 0.1  # 10% do capital por trade
        self.stop_loss_pct = 0.02   # 2% stop loss
        self.take_profit_pct = 0.04 # 4% take profit
        
    def run_backtest(self, 
                    data: pd.DataFrame, 
                    strategy_func: Callable,
                    strategy_params: Dict = None) -> BacktestResult:
        """
        Executa backtest de uma estratégia
        
        Args:
            data: DataFrame com colunas ['timestamp', 'open', 'high', 'low', 'close', 'volume']
            strategy_func: Função da estratégia
            strategy_params: Parâmetros da estratégia
        """
        logger.info(f"🚀 Iniciando backtest com {len(data)} pontos de dados")
        
        # Reset estado
        self.current_capital = self.initial_capital
        self.positions = {}
        self.trades = []
        self.equity_curve = []
        self.drawdown_curve = []
        
        # Ordena dados por timestamp
        data = data.sort_values('timestamp').reset_index(drop=True)
        
        # Executa estratégia em cada ponto
        for i in range(len(data)):
            current_data = data.iloc[:i+1]
            current_row = data.iloc[i]
            
            if len(current_data) < 20:  # Mínimo de dados para análise
                continue
            
            # Executa estratégia
            signal = self._execute_strategy(current_data, strategy_func, strategy_params)
            
            # Processa sinal
            if signal and signal.signal_type != SignalType.HOLD:
                self._process_signal(signal, current_row)
            
            # Atualiza posições existentes
            self._update_positions(current_row)
            
            # Registra curva de equity
            self._record_equity(current_row['timestamp'])
        
        # Fecha posições abertas no final
        self._close_all_positions(data.iloc[-1])
        
        # Calcula resultados
        return self._calculate_results()
    
    def _execute_strategy(self, 
                         data: pd.DataFrame, 
                         strategy_func: Callable, 
                         strategy_params: Dict = None) -> Optional[TradingSignal]:
        """Executa estratégia com dados disponíveis"""
        try:
            if strategy_params is None:
                strategy_params = {}
            
            # Prepara dados para estratégia
            prices = data['close'].tolist()
            highs = data['high'].tolist()
            lows = data['low'].tolist()
            
            # Executa estratégia
            if strategy_func == self.strategies.rsi_strategy:
                rsi = self.strategies.calculate_rsi(prices)
                return strategy_func(prices, rsi)
            
            elif strategy_func == self.strategies.macd_strategy:
                macd_line, macd_signal, macd_histogram = self.strategies.calculate_macd(prices)
                return strategy_func(prices, macd_line, macd_signal, macd_histogram)
            
            elif strategy_func == self.strategies.bollinger_strategy:
                upper, middle, lower = self.strategies.calculate_bollinger_bands(prices)
                return strategy_func(prices, prices[-1], upper, middle, lower)
            
            elif strategy_func == self.strategies.analyze_all_strategies:
                signals = strategy_func(prices, highs, lows)
                return self.strategies.get_consensus_signal(signals)
            
            else:
                # Estratégia customizada
                return strategy_func(data, **strategy_params)
                
        except Exception as e:
            logger.error(f"Erro ao executar estratégia: {e}")
            return None
    
    def _process_signal(self, signal: TradingSignal, current_row: pd.Series):
        """Processa sinal de trading"""
        symbol = signal.symbol
        current_price = current_row['close']
        timestamp = current_row['timestamp']
        
        # Verifica se já existe posição
        if symbol in self.positions:
            existing_trade = self.positions[symbol]
            
            # Fecha posição se sinal for oposto
            if (existing_trade.position_type == 'LONG' and 
                signal.signal_type in [SignalType.SELL, SignalType.STRONG_SELL]):
                self._close_position(symbol, current_price, timestamp, "Signal reversal")
            
            elif (existing_trade.position_type == 'SHORT' and 
                  signal.signal_type in [SignalType.BUY, SignalType.STRONG_BUY]):
                self._close_position(symbol, current_price, timestamp, "Signal reversal")
        
        # Abre nova posição
        elif signal.signal_type in [SignalType.BUY, SignalType.STRONG_BUY]:
            self._open_position(symbol, 'LONG', current_price, timestamp, signal.strategy)
        
        elif signal.signal_type in [SignalType.SELL, SignalType.STRONG_SELL]:
            self._open_position(symbol, 'SHORT', current_price, timestamp, signal.strategy)
    
    def _open_position(self, symbol: str, position_type: str, price: float, timestamp: datetime, strategy: str):
        """Abre nova posição"""
        # Calcula tamanho da posição
        position_value = self.current_capital * self.position_sizing
        size = position_value / price
        
        # Calcula stop loss e take profit
        if position_type == 'LONG':
            stop_loss = price * (1 - self.stop_loss_pct)
            take_profit = price * (1 + self.take_profit_pct)
        else:  # SHORT
            stop_loss = price * (1 + self.stop_loss_pct)
            take_profit = price * (1 - self.take_profit_pct)
        
        # Cria trade
        trade = Trade(
            symbol=symbol,
            entry_time=timestamp,
            exit_time=None,
            entry_price=price,
            exit_price=None,
            position_type=position_type,
            size=size,
            stop_loss=stop_loss,
            take_profit=take_profit,
            strategy=strategy
        )
        
        self.positions[symbol] = trade
        logger.info(f"📈 Abriu {position_type} em {symbol} a {price:.5f}")
    
    def _close_position(self, symbol: str, price: float, timestamp: datetime, reason: str):
        """Fecha posição existente"""
        if symbol not in self.positions:
            return
        
        trade = self.positions[symbol]
        trade.exit_time = timestamp
        trade.exit_price = price
        trade.exit_reason = reason
        
        # Calcula P&L
        if trade.position_type == 'LONG':
            pnl = (price - trade.entry_price) * trade.size
        else:  # SHORT
            pnl = (trade.entry_price - price) * trade.size
        
        # Aplica comissão
        pnl -= (trade.entry_price + price) * trade.size * self.commission
        
        trade.pnl = pnl
        trade.pnl_percent = (pnl / (trade.entry_price * trade.size)) * 100
        
        # Atualiza capital
        self.current_capital += pnl
        
        # Adiciona à lista de trades
        self.trades.append(trade)
        
        # Remove da posição ativa
        del self.positions[symbol]
        
        logger.info(f"📉 Fechou {trade.position_type} em {symbol} a {price:.5f}, P&L: {pnl:.2f}")
    
    def _update_positions(self, current_row: pd.Series):
        """Atualiza posições existentes (stop loss, take profit)"""
        current_price = current_row['close']
        timestamp = current_row['timestamp']
        
        positions_to_close = []
        
        for symbol, trade in self.positions.items():
            # Verifica stop loss
            if trade.position_type == 'LONG' and current_price <= trade.stop_loss:
                positions_to_close.append((symbol, trade.stop_loss, "Stop loss"))
            elif trade.position_type == 'SHORT' and current_price >= trade.stop_loss:
                positions_to_close.append((symbol, trade.stop_loss, "Stop loss"))
            
            # Verifica take profit
            elif trade.position_type == 'LONG' and current_price >= trade.take_profit:
                positions_to_close.append((symbol, trade.take_profit, "Take profit"))
            elif trade.position_type == 'SHORT' and current_price <= trade.take_profit:
                positions_to_close.append((symbol, trade.take_profit, "Take profit"))
        
        # Fecha posições
        for symbol, price, reason in positions_to_close:
            self._close_position(symbol, price, timestamp, reason)
    
    def _close_all_positions(self, last_row: pd.Series):
        """Fecha todas as posições abertas no final do backtest"""
        for symbol in list(self.positions.keys()):
            self._close_position(symbol, last_row['close'], last_row['timestamp'], "End of backtest")
    
    def _record_equity(self, timestamp: datetime):
        """Registra curva de equity"""
        total_equity = self.current_capital
        
        # Adiciona valor das posições abertas
        for trade in self.positions.values():
            if trade.position_type == 'LONG':
                total_equity += trade.size * trade.entry_price * 0.01  # Estimativa
            else:
                total_equity += trade.size * trade.entry_price * 0.01  # Estimativa
        
        self.equity_curve.append((timestamp, total_equity))
        
        # Calcula drawdown
        if len(self.equity_curve) > 1:
            peak = max([e[1] for e in self.equity_curve])
            drawdown = (peak - total_equity) / peak
            self.drawdown_curve.append((timestamp, drawdown))
    
    def _calculate_results(self) -> BacktestResult:
        """Calcula resultados finais do backtest"""
        if not self.trades:
            return BacktestResult(
                total_trades=0,
                winning_trades=0,
                losing_trades=0,
                win_rate=0.0,
                total_pnl=0.0,
                total_pnl_percent=0.0,
                max_drawdown=0.0,
                max_drawdown_percent=0.0,
                sharpe_ratio=0.0,
                profit_factor=0.0,
                avg_win=0.0,
                avg_loss=0.0,
                avg_trade=0.0,
                best_trade=0.0,
                worst_trade=0.0,
                total_return=0.0,
                annualized_return=0.0,
                volatility=0.0,
                trades=[],
                equity_curve=self.equity_curve,
                drawdown_curve=self.drawdown_curve
            )
        
        # Estatísticas básicas
        total_trades = len(self.trades)
        winning_trades = len([t for t in self.trades if t.pnl > 0])
        losing_trades = len([t for t in self.trades if t.pnl < 0])
        win_rate = winning_trades / total_trades if total_trades > 0 else 0.0
        
        # P&L
        total_pnl = sum([t.pnl for t in self.trades])
        total_pnl_percent = (total_pnl / self.initial_capital) * 100
        
        # Drawdown
        max_drawdown = max([d[1] for d in self.drawdown_curve]) if self.drawdown_curve else 0.0
        max_drawdown_percent = max_drawdown * 100
        
        # Retornos
        total_return = (self.current_capital - self.initial_capital) / self.initial_capital
        
        # Volatilidade
        if len(self.equity_curve) > 1:
            returns = []
            for i in range(1, len(self.equity_curve)):
                prev_equity = self.equity_curve[i-1][1]
                curr_equity = self.equity_curve[i][1]
                ret = (curr_equity - prev_equity) / prev_equity
                returns.append(ret)
            
            volatility = np.std(returns) * np.sqrt(252) if returns else 0.0  # Anualizado
        else:
            volatility = 0.0
        
        # Sharpe Ratio (assumindo risk-free rate de 0%)
        sharpe_ratio = (total_return / volatility) if volatility > 0 else 0.0
        
        # Profit Factor
        gross_profit = sum([t.pnl for t in self.trades if t.pnl > 0])
        gross_loss = abs(sum([t.pnl for t in self.trades if t.pnl < 0]))
        profit_factor = gross_profit / gross_loss if gross_loss > 0 else float('inf')
        
        # Estatísticas de trades
        pnls = [t.pnl for t in self.trades]
        avg_win = np.mean([t.pnl for t in self.trades if t.pnl > 0]) if winning_trades > 0 else 0.0
        avg_loss = np.mean([t.pnl for t in self.trades if t.pnl < 0]) if losing_trades > 0 else 0.0
        avg_trade = np.mean(pnls)
        best_trade = max(pnls) if pnls else 0.0
        worst_trade = min(pnls) if pnls else 0.0
        
        # Retorno anualizado (assumindo 252 dias de trading)
        if len(self.equity_curve) > 1:
            start_date = self.equity_curve[0][0]
            end_date = self.equity_curve[-1][0]
            days = (end_date - start_date).days
            annualized_return = ((1 + total_return) ** (252 / days) - 1) if days > 0 else 0.0
        else:
            annualized_return = 0.0
        
        return BacktestResult(
            total_trades=total_trades,
            winning_trades=winning_trades,
            losing_trades=losing_trades,
            win_rate=win_rate,
            total_pnl=total_pnl,
            total_pnl_percent=total_pnl_percent,
            max_drawdown=max_drawdown,
            max_drawdown_percent=max_drawdown_percent,
            sharpe_ratio=sharpe_ratio,
            profit_factor=profit_factor,
            avg_win=avg_win,
            avg_loss=avg_loss,
            avg_trade=avg_trade,
            best_trade=best_trade,
            worst_trade=worst_trade,
            total_return=total_return,
            annualized_return=annualized_return,
            volatility=volatility,
            trades=self.trades,
            equity_curve=self.equity_curve,
            drawdown_curve=self.drawdown_curve
        )
    
    def save_results(self, results: BacktestResult, filename: str):
        """Salva resultados do backtest em arquivo JSON"""
        output_dir = Path("backtest_results")
        output_dir.mkdir(exist_ok=True)
        
        # Converte para formato serializável
        results_dict = {
            'summary': {
                'total_trades': results.total_trades,
                'winning_trades': results.winning_trades,
                'losing_trades': results.losing_trades,
                'win_rate': results.win_rate,
                'total_pnl': results.total_pnl,
                'total_pnl_percent': results.total_pnl_percent,
                'max_drawdown': results.max_drawdown,
                'max_drawdown_percent': results.max_drawdown_percent,
                'sharpe_ratio': results.sharpe_ratio,
                'profit_factor': results.profit_factor,
                'total_return': results.total_return,
                'annualized_return': results.annualized_return,
                'volatility': results.volatility
            },
            'trades': [
                {
                    'symbol': t.symbol,
                    'entry_time': t.entry_time.isoformat(),
                    'exit_time': t.exit_time.isoformat() if t.exit_time else None,
                    'entry_price': t.entry_price,
                    'exit_price': t.exit_price,
                    'position_type': t.position_type,
                    'size': t.size,
                    'pnl': t.pnl,
                    'pnl_percent': t.pnl_percent,
                    'strategy': t.strategy,
                    'exit_reason': t.exit_reason
                }
                for t in results.trades
            ],
            'equity_curve': [
                {'timestamp': t.isoformat(), 'equity': e}
                for t, e in results.equity_curve
            ],
            'drawdown_curve': [
                {'timestamp': t.isoformat(), 'drawdown': d}
                for t, d in results.drawdown_curve
            ]
        }
        
        filepath = output_dir / f"{filename}.json"
        with open(filepath, 'w') as f:
            json.dump(results_dict, f, indent=2)
        
        logger.info(f"💾 Resultados salvos em {filepath}")
    
    def print_results(self, results: BacktestResult):
        """Imprime resultados do backtest de forma formatada"""
        print("\n" + "="*60)
        print("🎯 RESULTADOS DO BACKTEST")
        print("="*60)
        
        print(f"📊 Estatísticas Gerais:")
        print(f"  Total de Trades: {results.total_trades}")
        print(f"  Trades Vencedores: {results.winning_trades}")
        print(f"  Trades Perdedores: {results.losing_trades}")
        print(f"  Taxa de Acerto: {results.win_rate:.2%}")
        
        print(f"\n💰 Performance:")
        print(f"  P&L Total: ${results.total_pnl:,.2f} ({results.total_pnl_percent:+.2f}%)")
        print(f"  Retorno Total: {results.total_return:.2%}")
        print(f"  Retorno Anualizado: {results.annualized_return:.2%}")
        print(f"  Volatilidade: {results.volatility:.2%}")
        
        print(f"\n📈 Métricas de Risco:")
        print(f"  Máximo Drawdown: {results.max_drawdown_percent:.2f}%")
        print(f"  Sharpe Ratio: {results.sharpe_ratio:.2f}")
        print(f"  Profit Factor: {results.profit_factor:.2f}")
        
        print(f"\n📊 Estatísticas dos Trades:")
        print(f"  P&L Médio: ${results.avg_trade:,.2f}")
        print(f"  Ganho Médio: ${results.avg_win:,.2f}")
        print(f"  Perda Média: ${results.avg_loss:,.2f}")
        print(f"  Melhor Trade: ${results.best_trade:,.2f}")
        print(f"  Pior Trade: ${results.worst_trade:,.2f}")
        
        print("="*60)

# Função de teste
def test_backtesting_system():
    """Testa o sistema de backtesting"""
    print("🧪 Testando Sistema de Backtesting...")
    
    # Cria dados simulados
    dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')
    np.random.seed(42)
    
    # Simula preços com tendência de alta
    base_price = 1.1000
    prices = []
    for i in range(len(dates)):
        trend = 0.0001 * i  # Tendência de alta
        noise = np.random.normal(0, 0.002)  # Ruído
        price = base_price + trend + noise
        prices.append(max(price, 0.5))  # Preço mínimo
    
    # Cria DataFrame
    data = pd.DataFrame({
        'timestamp': dates,
        'open': prices,
        'high': [p * 1.001 for p in prices],
        'low': [p * 0.999 for p in prices],
        'close': prices,
        'volume': np.random.randint(1000, 10000, len(dates))
    })
    
    # Inicializa sistema
    backtest = BacktestingSystem(initial_capital=10000.0)
    
    # Executa backtest com estratégia RSI
    print("\n📊 Executando backtest com estratégia RSI...")
    results = backtest.run_backtest(
        data=data,
        strategy_func=backtest.strategies.rsi_strategy
    )
    
    # Mostra resultados
    backtest.print_results(results)
    
    # Salva resultados
    backtest.save_results(results, "rsi_strategy_backtest")
    
    print("\n🎉 Teste de backtesting concluído!")

if __name__ == "__main__":
    test_backtesting_system()
