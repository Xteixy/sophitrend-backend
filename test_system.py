"""
🧪 Script de Teste para SOPHITREND
Testa todos os componentes do sistema
"""

import asyncio
import sys
import os

# Adiciona o diretório src ao path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from ai.sophitrend_ai import SophitrendAI
from services.market_service import MarketDataService
from services.news_service import NewsAnalysisService
from database.database import DatabaseManager

async def test_ai_system():
    """Testa o sistema de IA"""
    print("🧠 Testando Sistema de IA...")
    
    try:
        ai = SophitrendAI()
        
        # Testa treinamento
        print("  📚 Treinando modelos...")
        training_result = await ai.train_models("EURUSD")
        print(f"    ✅ Treinamento: {training_result['status']}")
        
        # Testa predição
        print("  🔮 Testando predição...")
        prediction = await ai.predict_trend("EURUSD")
        if "error" not in prediction:
            print(f"    ✅ Predição: {prediction['prediction']} (Confiança: {prediction['confidence']}%)")
        else:
            print(f"    ❌ Erro na predição: {prediction['error']}")
        
        # Testa análise de todos os pares
        print("  🌍 Analisando todos os pares...")
        all_analysis = await ai.analyze_all_major_pairs()
        print(f"    ✅ Pares analisados: {len(all_analysis)}")
        
        return True
        
    except Exception as e:
        print(f"    ❌ Erro no sistema de IA: {e}")
        return False

async def test_market_service():
    """Testa o serviço de mercado"""
    print("📈 Testando Serviço de Mercado...")
    
    try:
        async with MarketDataService() as market_service:
            await market_service.initialize()
            
            # Testa obtenção de dados
            print("  📊 Obtendo dados de mercado...")
            market_data = await market_service.get_market_data("EURUSD")
            if market_data:
                print(f"    ✅ Dados obtidos para EURUSD: {market_data['close']}")
            else:
                print("    ⚠️ Dados não disponíveis (simulado)")
            
            # Testa análise de todos os pares
            print("  🔍 Analisando todos os pares...")
            all_data = await market_service.get_all_major_pairs_data()
            print(f"    ✅ Pares com dados: {len(all_data)}")
            
        return True
        
    except Exception as e:
        print(f"    ❌ Erro no serviço de mercado: {e}")
        return False

async def test_news_service():
    """Testa o serviço de notícias"""
    print("📰 Testando Serviço de Notícias...")
    
    try:
        async with NewsAnalysisService() as news_service:
            await news_service.initialize()
            
            # Testa análise de sentimento
            print("  🎭 Analisando sentimento do mercado...")
            sentiment = await news_service.analyze_market_sentiment()
            print(f"    ✅ Sentimento: {sentiment['overall_sentiment']} ({sentiment['sentiment_score']:.3f})")
            
            # Testa resumo de notícias
            print("  📋 Obtendo resumo de notícias...")
            summary = await news_service.get_news_summary(24)
            print(f"    ✅ Total de notícias: {summary['total_news']}")
            
        return True
        
    except Exception as e:
        print(f"    ❌ Erro no serviço de notícias: {e}")
        return False

async def test_database():
    """Testa o banco de dados"""
    print("🗄️ Testando Banco de Dados...")
    
    try:
        db = DatabaseManager()
        await db.initialize()
        
        # Testa salvamento de predição
        print("  💾 Salvando predição de teste...")
        test_prediction = {
            "symbol": "TEST",
            "timestamp": "2024-01-01T00:00:00",
            "prediction": "UP",
            "confidence": 85.5,
            "trend_strength": 0.7,
            "current_price": 1.1000,
            "model_predictions": {"test": "UP"},
            "technical_indicators": {"rsi": 65.0},
            "analysis_summary": "Teste de sistema"
        }
        
        prediction_id = await db.save_prediction(test_prediction)
        print(f"    ✅ Predição salva: {prediction_id}")
        
        # Testa estatísticas
        print("  📊 Obtendo estatísticas...")
        stats = await db.get_performance_stats()
        print(f"    ✅ Total de predições: {stats['total_predictions']}")
        
        # Limpa dados de teste
        await db.cleanup_old_data(0)  # Remove dados de hoje
        
        await db.close()
        return True
        
    except Exception as e:
        print(f"    ❌ Erro no banco de dados: {e}")
        return False

async def test_integration():
    """Testa integração entre componentes"""
    print("🔗 Testando Integração...")
    
    try:
        # Inicializa todos os serviços
        ai = SophitrendAI()
        db = DatabaseManager()
        
        await db.initialize()
        
        # Treina modelo
        print("  🚀 Treinando modelo...")
        await ai.train_models("EURUSD")
        
        # Faz predição
        print("  🔮 Fazendo predição...")
        prediction = await ai.predict_trend("EURUSD")
        
        # Salva no banco
        print("  💾 Salvando no banco...")
        if "error" not in prediction:
            await db.save_prediction(prediction)
            print("    ✅ Integração funcionando!")
        else:
            print("    ❌ Erro na predição")
        
        await db.close()
        return True
        
    except Exception as e:
        print(f"    ❌ Erro na integração: {e}")
        return False

async def main():
    """Função principal de teste"""
    print("🚀 SOPHITREND - Teste do Sistema")
    print("=" * 50)
    
    results = {}
    
    # Testa cada componente
    results['ai'] = await test_ai_system()
    print()
    
    results['market'] = await test_market_service()
    print()
    
    results['news'] = await test_news_service()
    print()
    
    results['database'] = await test_database()
    print()
    
    results['integration'] = await test_integration()
    print()
    
    # Resumo dos resultados
    print("📊 RESUMO DOS TESTES")
    print("=" * 50)
    
    total_tests = len(results)
    passed_tests = sum(results.values())
    
    for component, result in results.items():
        status = "✅ PASSOU" if result else "❌ FALHOU"
        print(f"{component.upper():15} : {status}")
    
    print(f"\nTotal: {passed_tests}/{total_tests} testes passaram")
    
    if passed_tests == total_tests:
        print("🎉 Todos os testes passaram! Sistema funcionando perfeitamente!")
        return True
    else:
        print("⚠️ Alguns testes falharam. Verifique os logs acima.")
        return False

if __name__ == "__main__":
    try:
        success = asyncio.run(main())
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n⏹️ Teste interrompido pelo usuário")
        sys.exit(1)
    except Exception as e:
        print(f"\n💥 Erro fatal: {e}")
        sys.exit(1)
