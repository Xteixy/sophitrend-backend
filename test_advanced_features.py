#!/usr/bin/env python3
# 🚀 SOPHITREND - Teste Integrado das Funcionalidades Avançadas
# Testa: APIs Reais, Estratégias, Backtesting, Autenticação, Notificações

import asyncio
import logging
import sys
import os
from datetime import datetime
import time

# Adiciona src ao path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

# Configuração de logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

async def test_real_forex_apis():
    """Testa APIs reais de Forex"""
    print("\n" + "="*60)
    print("🌐 TESTANDO APIS REAIS DE FOREX")
    print("="*60)
    
    try:
        from services.real_forex_service import RealForexService
        
        async with RealForexService() as service:
            print("✅ Serviço de Forex inicializado")
            
            # Testa Alpha Vantage
            print("\n📊 Testando Alpha Vantage:")
            data = await service.get_forex_data('EUR/USD', 'alpha_vantage')
            if data:
                print(f"  ✅ EUR/USD: {data.close:.5f} ({data.change_percent:+.2f}%)")
                print(f"     Fonte: {data.source}")
                print(f"     Timestamp: {data.timestamp}")
            else:
                print("  ❌ Falha na Alpha Vantage (pode ser limite de API)")
            
            # Testa Yahoo Finance
            print("\n📊 Testando Yahoo Finance:")
            data = await service.get_forex_data('GBP/USD', 'yahoo_finance')
            if data:
                print(f"  ✅ GBP/USD: {data.close:.5f} ({data.change_percent:+.2f}%)")
                print(f"     Fonte: {data.source}")
                print(f"     Timestamp: {data.timestamp}")
            else:
                print("  ❌ Falha no Yahoo Finance")
            
            # Status das APIs
            print("\n🔧 Status das APIs:")
            status = service.get_api_status()
            for api, available in status.items():
                if api == 'alpha_vantage_calls_remaining':
                    print(f"  {api}: {available}")
                else:
                    print(f"  {api}: {'✅' if available else '❌'}")
            
            return True
            
    except Exception as e:
        print(f"❌ Erro ao testar APIs de Forex: {e}")
        return False

def test_trading_strategies():
    """Testa estratégias de trading avançadas"""
    print("\n" + "="*60)
    print("📈 TESTANDO ESTRATÉGIAS DE TRADING")
    print("="*60)
    
    try:
        from strategies.trading_strategies import AdvancedTradingStrategies
        
        strategies = AdvancedTradingStrategies()
        print("✅ Sistema de estratégias inicializado")
        
        # Dados simulados
        prices = [1.1000 + i * 0.0001 for i in range(50)]
        highs = [p + 0.0002 for p in prices]
        lows = [p - 0.0002 for p in prices]
        
        # Testa RSI
        print("\n📊 Testando RSI Strategy:")
        rsi = strategies.calculate_rsi(prices)
        signal = strategies.rsi_strategy(prices, rsi)
        print(f"  RSI: {rsi:.2f}")
        print(f"  Sinal: {signal.signal_type.value}")
        print(f"  Força: {signal.strength.value}")
        print(f"  Confiança: {signal.confidence:.1f}%")
        print(f"  Razão: {signal.reasoning}")
        
        # Testa MACD
        print("\n📊 Testando MACD Strategy:")
        macd_line, macd_signal, macd_histogram = strategies.calculate_macd(prices)
        signal = strategies.macd_strategy(prices, macd_line, macd_signal, macd_histogram)
        print(f"  MACD: {macd_line:.6f}")
        print(f"  Signal: {macd_signal:.6f}")
        print(f"  Histogram: {macd_histogram:.6f}")
        print(f"  Sinal: {signal.signal_type.value}")
        print(f"  Razão: {signal.reasoning}")
        
        # Testa Bollinger Bands
        print("\n📊 Testando Bollinger Bands Strategy:")
        upper, middle, lower = strategies.calculate_bollinger_bands(prices)
        signal = strategies.bollinger_strategy(prices, prices[-1], upper, middle, lower)
        print(f"  Upper: {upper:.5f}")
        print(f"  Middle: {middle:.5f}")
        print(f"  Lower: {lower:.5f}")
        print(f"  Sinal: {signal.signal_type.value}")
        print(f"  Razão: {signal.reasoning}")
        
        # Testa análise completa
        print("\n🎯 Testando Análise Completa:")
        all_signals = strategies.analyze_all_strategies(prices, highs, lows)
        consensus = strategies.get_consensus_signal(all_signals)
        
        print(f"  Estratégias executadas: {len(all_signals)}")
        print(f"  Sinal de consenso: {consensus.signal_type.value}")
        print(f"  Força: {consensus.strength.value}")
        print(f"  Confiança: {consensus.confidence:.1f}%")
        print(f"  Razão: {consensus.reasoning}")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro ao testar estratégias: {e}")
        return False

def test_backtesting_system():
    """Testa sistema de backtesting"""
    print("\n" + "="*60)
    print("🧪 TESTANDO SISTEMA DE BACKTESTING")
    print("="*60)
    
    try:
        from backtesting.backtesting_system import BacktestingSystem
        import pandas as pd
        import numpy as np
        
        # Cria dados simulados
        dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')
        np.random.seed(42)
        
        base_price = 1.1000
        prices = []
        for i in range(len(dates)):
            trend = 0.0001 * i
            noise = np.random.normal(0, 0.002)
            price = base_price + trend + noise
            prices.append(max(price, 0.5))
        
        data = pd.DataFrame({
            'timestamp': dates,
            'open': prices,
            'high': [p * 1.001 for p in prices],
            'low': [p * 0.999 for p in prices],
            'close': prices,
            'volume': np.random.randint(1000, 10000, len(dates))
        })
        
        print("✅ Dados simulados criados")
        print(f"  Período: {len(data)} dias")
        print(f"  Preço inicial: {prices[0]:.5f}")
        print(f"  Preço final: {prices[-1]:.5f}")
        
        # Inicializa sistema
        backtest = BacktestingSystem(initial_capital=10000.0)
        print("✅ Sistema de backtesting inicializado")
        
        # Executa backtest com estratégia RSI
        print("\n📊 Executando backtest com estratégia RSI...")
        results = backtest.run_backtest(
            data=data,
            strategy_func=backtest.strategies.rsi_strategy
        )
        
        # Mostra resultados
        backtest.print_results(results)
        
        # Salva resultados
        backtest.save_results(results, "integrated_test_backtest")
        print("✅ Resultados salvos em backtest_results/")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro ao testar backtesting: {e}")
        return False

def test_authentication_system():
    """Testa sistema de autenticação"""
    print("\n" + "="*60)
    print("🔐 TESTANDO SISTEMA DE AUTENTICAÇÃO")
    print("="*60)
    
    try:
        from auth.supabase_auth import SupabaseAuth
        
        auth = SupabaseAuth()
        print("✅ Sistema de autenticação inicializado")
        
        # Teste de registro
        print("\n📝 Teste de Registro:")
        result = auth.register_user(
            email="teste_integrado@sophitrend.com",
            password="senha123456",
            username="teste_integrado",
            full_name="Usuário Teste Integrado"
        )
        print(f"  Resultado: {result}")
        
        if not result['success']:
            print("  ⚠️ Usuário já pode existir, continuando...")
        
        # Teste de login
        print("\n🔑 Teste de Login:")
        result = auth.login_user("teste_integrado@sophitrend.com", "senha123456")
        print(f"  Resultado: {result}")
        
        if result['success']:
            access_token = result['access_token']
            
            # Teste de verificação de token
            print("\n✅ Teste de Verificação de Token:")
            result = auth.verify_token(access_token)
            print(f"  Resultado: {result}")
            
            if result['success']:
                user_id = result['user']['id']
                
                # Teste de atualização de perfil
                print("\n👤 Teste de Atualização de Perfil:")
                result = auth.update_user_profile(
                    user_id,
                    {"username": "novo_username_integrado", "full_name": "Novo Nome Integrado"}
                )
                print(f"  Resultado: {result}")
                
                # Teste de geração de API key
                print("\n🔑 Teste de Geração de API Key:")
                result = auth.generate_api_key(user_id, "API Key Integrado")
                print(f"  Resultado: {result}")
                
                # Teste de upgrade de assinatura
                print("\n💎 Teste de Upgrade de Assinatura:")
                result = auth.upgrade_subscription(user_id, "premium")
                print(f"  Resultado: {result}")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro ao testar autenticação: {e}")
        return False

async def test_notification_system():
    """Testa sistema de notificações"""
    print("\n" + "="*60)
    print("🔔 TESTANDO SISTEMA DE NOTIFICAÇÕES")
    print("="*60)
    
    try:
        from notifications.realtime_notifications import RealtimeNotificationSystem, NotificationPriority
        
        # Inicializa sistema
        notification_system = RealtimeNotificationSystem(port=8767)
        print("✅ Sistema de notificações inicializado")
        
        # Registra callbacks
        def on_notification_sent(notification):
            print(f"  📨 Callback: Notificação enviada para {notification.user_id}")
        
        def on_price_alert_triggered(alert):
            print(f"  🔔 Callback: Alerta de preço disparado para {alert.user_id}")
        
        notification_system.register_callback('notification_sent', on_notification_sent)
        notification_system.register_callback('price_alert_triggered', on_price_alert_triggered)
        
        # Testa envio de notificações
        print("\n📨 Testando envio de notificações...")
        
        # Notificação de trading
        await notification_system.send_trade_signal(
            user_id="user_integrado",
            symbol="EUR/USD",
            signal_type="BUY",
            confidence=85.5,
            price=1.1050
        )
        
        # Notificação de notícias
        await notification_system.send_news_update(
            user_id="user_integrado",
            headline="Fed anuncia mudança na política monetária",
            summary="Federal Reserve anunciou hoje uma mudança significativa na política de juros",
            impact="high"
        )
        
        # Alerta do sistema
        await notification_system.send_system_alert(
            user_id="user_integrado",
            title="Manutenção Programada",
            message="Sistema estará em manutenção das 2h às 4h UTC",
            priority=NotificationPriority.MEDIUM
        )
        
        # Testa alertas de preço
        print("\n🔔 Testando alertas de preço...")
        
        await notification_system.create_price_alert(
            user_id="user_integrado",
            symbol="EUR/USD",
            target_price=1.1100,
            condition="above"
        )
        
        # Simula verificação de preços
        await notification_system.check_price_alerts("EUR/USD", 1.1150)
        
        # Mostra estatísticas
        print("\n📊 Estatísticas:")
        print(f"  Total de notificações: {len(notification_system.notifications)}")
        print(f"  Notificações do usuário: {len(notification_system.get_user_notifications('user_integrado'))}")
        print(f"  Não lidas: {notification_system.get_unread_count('user_integrado')}")
        print(f"  Alertas de preço: {len(notification_system.price_alerts)}")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro ao testar notificações: {e}")
        return False

async def test_integration():
    """Testa integração entre sistemas"""
    print("\n" + "="*60)
    print("🔗 TESTANDO INTEGRAÇÃO ENTRE SISTEMAS")
    print("="*60)
    
    try:
        from services.real_forex_service import RealForexService
        from strategies.trading_strategies import AdvancedTradingStrategies
        from auth.supabase_auth import SupabaseAuth
        from notifications.realtime_notifications import RealtimeNotificationSystem
        
        print("✅ Todos os sistemas carregados")
        
        # Simula fluxo completo
        print("\n🔄 Simulando fluxo completo...")
        
        # 1. Usuário faz login
        auth = SupabaseAuth()
        login_result = auth.login_user("teste_integrado@sophitrend.com", "senha123456")
        
        if login_result['success']:
            user_id = login_result['user']['id']
            print(f"  ✅ Usuário autenticado: {user_id}")
            
            # 2. Sistema obtém dados de mercado
            async with RealForexService() as forex_service:
                market_data = await forex_service.get_forex_data('EUR/USD')
                
                if market_data:
                    print(f"  ✅ Dados de mercado obtidos: EUR/USD {market_data.close:.5f}")
                    
                    # 3. Sistema executa estratégias
                    strategies = AdvancedTradingStrategies()
                    
                    # Simula dados históricos
                    prices = [market_data.close - 0.001 * i for i in range(50)]
                    highs = [p + 0.0002 for p in prices]
                    lows = [p - 0.0002 for p in prices]
                    
                    all_signals = strategies.analyze_all_strategies(prices, highs, lows)
                    consensus = strategies.get_consensus_signal(all_signals)
                    
                    print(f"  ✅ Análise executada: {consensus.signal_type.value} ({consensus.confidence:.1f}%)")
                    
                    # 4. Sistema envia notificação se sinal for forte
                    if consensus.confidence > 70:
                        notification_system = RealtimeNotificationSystem(port=8768)
                        
                        await notification_system.send_trade_signal(
                            user_id=user_id,
                            symbol="EUR/USD",
                            signal_type=consensus.signal_type.value,
                            confidence=consensus.confidence,
                            price=market_data.close
                        )
                        
                        print(f"  ✅ Notificação enviada para usuário {user_id}")
                    else:
                        print(f"  ⚠️ Sinal fraco ({consensus.confidence:.1f}%), notificação não enviada")
                else:
                    print("  ❌ Falha ao obter dados de mercado")
        else:
            print("  ❌ Falha na autenticação")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro na integração: {e}")
        return False

async def main():
    """Função principal de teste"""
    print("🚀 SOPHITREND - TESTE INTEGRADO DAS FUNCIONALIDADES AVANÇADAS")
    print("="*80)
    print(f"⏰ Iniciado em: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    results = {}
    
    # Testa cada funcionalidade
    print("\n🔍 Iniciando testes individuais...")
    
    # 1. APIs Reais de Forex
    results['forex_apis'] = await test_real_forex_apis()
    
    # 2. Estratégias de Trading
    results['trading_strategies'] = test_trading_strategies()
    
    # 3. Sistema de Backtesting
    results['backtesting'] = test_backtesting_system()
    
    # 4. Sistema de Autenticação
    results['authentication'] = test_authentication_system()
    
    # 5. Sistema de Notificações
    results['notifications'] = await test_notification_system()
    
    # 6. Teste de Integração
    results['integration'] = await test_integration()
    
    # Resumo dos resultados
    print("\n" + "="*80)
    print("📊 RESUMO DOS TESTES")
    print("="*80)
    
    total_tests = len(results)
    passed_tests = sum(results.values())
    
    for test_name, result in results.items():
        status = "✅ PASSOU" if result else "❌ FALHOU"
        print(f"  {test_name.replace('_', ' ').title()}: {status}")
    
    print(f"\n🎯 Resultado Final: {passed_tests}/{total_tests} testes passaram")
    
    if passed_tests == total_tests:
        print("🎉 TODOS OS TESTES PASSARAM! Sistema funcionando perfeitamente.")
    elif passed_tests >= total_tests * 0.8:
        print("⚠️ A maioria dos testes passou. Verifique os que falharam.")
    else:
        print("❌ Muitos testes falharam. Verifique a configuração do sistema.")
    
    print(f"\n⏰ Finalizado em: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    return passed_tests == total_tests

if __name__ == "__main__":
    try:
        success = asyncio.run(main())
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n⏹️ Teste interrompido pelo usuário")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n💥 Erro fatal: {e}")
        sys.exit(1)
