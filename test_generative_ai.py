#!/usr/bin/env python3
# 🚀 SOPHITREND - Teste do Sistema de IA Generativa Avançada
# Testa: GPT-4, Multi-Modal AI, Auto-ML, Sentiment Analysis Avançado

import asyncio
import logging
import sys
import os
from datetime import datetime
import pandas as pd
import numpy as np

# Adiciona src ao path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

# Configuração de logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

async def test_gpt4_integration():
    """Testa integração com GPT-4"""
    print("🧠 Testando Integração GPT-4...")
    
    try:
        from src.ai.generative_ai_system import GenerativeAISystem
        
        async with GenerativeAISystem() as ai_system:
            # Testa análise de notícias
            news_data = {
                'headline': 'EUR/USD sobe com dados econômicos positivos da zona euro',
                'content': 'O par EUR/USD registrou ganhos significativos após a publicação de dados econômicos positivos da zona euro, incluindo melhoras no PMI de manufatura e serviços.',
                'source': 'Reuters',
                'url': 'https://example.com/news1',
                'symbol': 'EUR/USD'
            }
            
            analysis = await ai_system.analyze_news_with_gpt4(news_data)
            
            if analysis:
                print(f"  ✅ Análise GPT-4: {analysis.sentiment_score:.3f} (confiança: {analysis.confidence:.3f})")
                print(f"  📊 Impacto: {analysis.impact_level}")
                print(f"  💡 Implicações: {analysis.trading_implications[:100]}...")
                return True
            else:
                print("  ❌ Falha na análise GPT-4")
                return False
                
    except Exception as e:
        print(f"  ❌ Erro no teste GPT-4: {e}")
        return False

async def test_multi_modal_ai():
    """Testa análise Multi-Modal"""
    print("🔍 Testando Análise Multi-Modal...")
    
    try:
        from src.ai.generative_ai_system import GenerativeAISystem
        
        async with GenerativeAISystem() as ai_system:
            # Testa análise multi-modal
            analysis = await ai_system.perform_multi_modal_analysis('EUR/USD')
            
            if analysis:
                print(f"  ✅ Análise Multi-Modal concluída para {analysis.symbol}")
                print(f"  📈 Sinal de Consenso: {analysis.consensus_signal}")
                print(f"  🎯 Confiança: {analysis.confidence_score:.3f}")
                print(f"  📰 Notícias analisadas: {analysis.news_sentiment.get('news_count', 0)}")
                print(f"  🌐 Posts sociais: {analysis.social_sentiment.get('posts_count', 0)}")
                print(f"  📊 Contexto: {analysis.market_context}")
                return True
            else:
                print("  ❌ Falha na análise Multi-Modal")
                return False
                
    except Exception as e:
        print(f"  ❌ Erro no teste Multi-Modal: {e}")
        return False

def test_auto_ml_system():
    """Testa sistema Auto-ML"""
    print("🤖 Testando Sistema Auto-ML...")
    
    try:
        from src.ai.generative_ai_system import GenerativeAISystem
        
        ai_system = GenerativeAISystem()
        
        # Gera dados simulados para treinamento
        np.random.seed(42)
        dates = pd.date_range('2023-01-01', periods=100, freq='D')
        
        historical_data = pd.DataFrame({
            'date': dates,
            'open': np.random.uniform(1.05, 1.15, 100),
            'high': np.random.uniform(1.06, 1.16, 100),
            'low': np.random.uniform(1.04, 1.14, 100),
            'close': np.random.uniform(1.05, 1.15, 100),
            'volume': np.random.uniform(1000, 10000, 100),
            'rsi': np.random.uniform(20, 80, 100),
            'macd': np.random.uniform(-0.01, 0.01, 100),
            'price_change': np.random.uniform(-0.02, 0.02, 100)
        })
        
        # Treina modelo Auto-ML
        result = ai_system.train_auto_ml_model('EUR/USD', historical_data, 'price_change')
        
        if result:
            print(f"  ✅ Modelo Auto-ML treinado: {result.model_name}")
            print(f"  📊 Performance: {result.performance_metrics['cv_score']:.4f}")
            print(f"  ⏱️ Tempo de treinamento: {result.training_time:.2f}s")
            print(f"  📈 Taxa de melhoria: {result.improvement_rate:.2f}%")
            print(f"  🔧 Hiperparâmetros: {result.hyperparameters}")
            return True
        else:
            print("  ❌ Falha no treinamento Auto-ML")
            return False
            
    except Exception as e:
        print(f"  ❌ Erro no teste Auto-ML: {e}")
        return False

async def test_sentiment_analysis():
    """Testa análise de sentimento avançada"""
    print("😊 Testando Análise de Sentimento Avançada...")
    
    try:
        from src.ai.generative_ai_system import GenerativeAISystem
        
        async with GenerativeAISystem() as ai_system:
            # Testa análise de redes sociais
            symbol = 'EUR/USD'
            
            # Twitter
            twitter_data = await ai_system.fetch_twitter_sentiment(symbol)
            print(f"  🐦 Twitter: {len(twitter_data)} posts analisados")
            
            # Reddit
            reddit_data = await ai_system.fetch_reddit_sentiment(symbol)
            print(f"  📱 Reddit: {len(reddit_data)} posts analisados")
            
            # Telegram
            telegram_data = await ai_system.fetch_telegram_sentiment(symbol)
            print(f"  📢 Telegram: {len(telegram_data)} mensagens analisadas")
            
            # Status do sistema
            status = ai_system.get_system_status()
            print(f"  🔧 Status do sistema:")
            print(f"    - OpenAI: {'✅' if status['openai_configured'] else '❌'}")
            print(f"    - Twitter: {'✅' if status['twitter_configured'] else '❌'}")
            print(f"    - Reddit: {'✅' if status['reddit_configured'] else '❌'}")
            print(f"    - Telegram: {'✅' if status['telegram_configured'] else '❌'}")
            print(f"    - Modelos treinados: {status['models_trained']}")
            
            return True
            
    except Exception as e:
        print(f"  ❌ Erro no teste de Sentiment Analysis: {e}")
        return False

async def test_integration():
    """Testa integração completa do sistema"""
    print("🔗 Testando Integração Completa...")
    
    try:
        from src.ai.generative_ai_system import GenerativeAISystem
        
        async with GenerativeAISystem() as ai_system:
            # Simula cenário completo de trading
            symbol = 'EUR/USD'
            
            print(f"  📊 Analisando {symbol} com IA Generativa...")
            
            # 1. Análise Multi-Modal
            analysis = await ai_system.perform_multi_modal_analysis(symbol)
            
            if not analysis:
                print("  ❌ Falha na análise multi-modal")
                return False
            
            # 2. Gera sinal de trading
            signal = analysis.consensus_signal
            confidence = analysis.confidence_score
            
            print(f"  🎯 Sinal Gerado: {signal}")
            print(f"  🎯 Confiança: {confidence:.3f}")
            
            # 3. Avalia risco
            risk = analysis.risk_assessment
            print(f"  ⚠️ Nível de Risco: {risk.get('risk_level', 'UNKNOWN')}")
            
            # 4. Contexto de mercado
            context = analysis.market_context
            print(f"  🌍 Contexto: {context}")
            
            # 5. Otimização automática
            if ai_system.auto_optimization_enabled:
                ai_system.auto_optimize_models()
                print("  🔄 Otimização automática executada")
            
            return True
            
    except Exception as e:
        print(f"  ❌ Erro no teste de integração: {e}")
        return False

async def main():
    """Função principal de teste"""
    print("🚀 SOPHITREND - TESTE DO SISTEMA DE IA GENERATIVA AVANÇADA")
    print("="*80)
    print(f"⏰ Iniciado em: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("🧠 Testando funcionalidades revolucionárias...")
    
    results = {}
    
    # Testa cada funcionalidade
    print("\n🔍 Iniciando testes individuais...")
    
    # 1. GPT-4 Integration
    results['gpt4_integration'] = await test_gpt4_integration()
    
    # 2. Multi-Modal AI
    results['multi_modal_ai'] = await test_multi_modal_ai()
    
    # 3. Auto-ML System
    results['auto_ml_system'] = test_auto_ml_system()
    
    # 4. Sentiment Analysis Avançado
    results['sentiment_analysis'] = await test_sentiment_analysis()
    
    # 5. Integração Completa
    results['integration'] = await test_integration()
    
    # Resumo dos resultados
    print("\n" + "="*80)
    print("📊 RESUMO DOS TESTES DE IA GENERATIVA")
    print("="*80)
    
    total_tests = len(results)
    passed_tests = sum(results.values())
    
    for test_name, result in results.items():
        status = "✅ PASSOU" if result else "❌ FALHOU"
        print(f"  {test_name.replace('_', ' ').title()}: {status}")
    
    print(f"\n🎯 Resultado Final: {passed_tests}/{total_tests} testes passaram")
    
    if passed_tests == total_tests:
        print("🎉 TODOS OS TESTES PASSARAM! Sistema de IA Generativa funcionando perfeitamente.")
        print("🚀 SOPHITREND agora possui funcionalidades revolucionárias de IA!")
    elif passed_tests >= total_tests * 0.8:
        print("⚠️ A maioria dos testes passou. Verifique as configurações de API.")
    else:
        print("❌ Muitos testes falharam. Verifique as dependências e configurações.")
    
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
