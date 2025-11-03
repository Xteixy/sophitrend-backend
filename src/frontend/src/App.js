import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import './App.css';

// Componentes principais
import Header from './components/Header';
import Hero from './components/Hero';
import Features from './components/Features';
import LiveSignals from './components/LiveSignals';
import Products from './components/Products';
import Testimonials from './components/Testimonials';
import Footer from './components/Footer';
import Dashboard from './components/Dashboard';

// Novos componentes
import Blog from './components/Blog';
import BlogPostDetail from './components/BlogPostDetail';
import Newsletter from './components/Newsletter';
import PremiumProducts from './components/PremiumProducts';

const App = () => {
  const [isLoading, setIsLoading] = useState(true);
  const [systemStatus, setSystemStatus] = useState('initializing');

  // Simular inicialização do sistema SOPHITREND
  useEffect(() => {
    const initializeSystem = async () => {
      // Simular carregamento do sistema
      setSystemStatus('loading-ai');
      await new Promise(resolve => setTimeout(resolve, 2000));
      
      setSystemStatus('loading-data');
      await new Promise(resolve => setTimeout(resolve, 1500));
      
      setSystemStatus('connecting-apis');
      await new Promise(resolve => setTimeout(resolve, 1000));
      
      setSystemStatus('ready');
      await new Promise(resolve => setTimeout(resolve, 500));
      
      setIsLoading(false);
    };

    initializeSystem();
  }, []);

  // Tela de carregamento
  if (isLoading) {
    return (
      <div className="min-h-screen bg-gradient-to-b from-dark-bg to-darker-bg flex items-center justify-center">
        <div className="text-center">
          {/* Logo SOPHITREND */}
          <div className="mb-8">
            <div className="text-6xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-primary-color to-accent-color mb-4">
              SOPHITREND
            </div>
            <div className="text-xl text-gray-300">Sistema de IA Avançado para Forex</div>
          </div>

          {/* Status do sistema */}
          <div className="bg-card-bg rounded-2xl p-8 border border-gray-800 max-w-md mx-auto">
            <div className="mb-6">
              <div className="w-16 h-16 border-4 border-primary-color border-t-transparent rounded-full animate-spin mx-auto mb-4"></div>
              <div className="text-white font-semibold mb-2">Inicializando Sistema...</div>
              <div className="text-gray-400 text-sm">
                {systemStatus === 'initializing' && 'Preparando ambiente...'}
                {systemStatus === 'loading-ai' && 'Carregando modelos de IA...'}
                {systemStatus === 'loading-data' && 'Conectando APIs de mercado...'}
                {systemStatus === 'connecting-apis' && 'Estabelecendo conexões...'}
                {systemStatus === 'ready' && 'Sistema pronto!'}
              </div>
            </div>

            {/* Barra de progresso */}
            <div className="w-full bg-gray-700 rounded-full h-2 mb-4">
              <div 
                className={`h-2 rounded-full transition-all duration-500 ${
                  systemStatus === 'initializing' ? 'w-20' :
                  systemStatus === 'loading-ai' ? 'w-40' :
                  systemStatus === 'loading-data' ? 'w-60' :
                  systemStatus === 'connecting-apis' ? 'w-80' :
                  'w-full bg-primary-color'
                }`}
              ></div>
            </div>

            {/* Estatísticas do sistema */}
            <div className="grid grid-cols-3 gap-4 text-center text-sm">
              <div>
                <div className="text-primary-color font-bold">AI Models</div>
                <div className="text-gray-400">3/3 Loaded</div>
              </div>
              <div>
                <div className="text-secondary-color font-bold">APIs</div>
                <div className="text-gray-400">5/5 Connected</div>
              </div>
              <div>
                <div className="text-accent-color font-bold">Status</div>
                <div className="text-gray-400">
                  {systemStatus === 'ready' ? 'Ready' : 'Loading...'}
                </div>
              </div>
            </div>
          </div>

          {/* Informações do sistema */}
          <div className="mt-8 text-gray-400 text-sm max-w-2xl mx-auto">
            <p>
              O SOPHITREND está analisando 50.000+ dados históricos e treinando algoritmos de IA 
              para detectar padrões de mercado com precisão cirúrgica.
            </p>
          </div>
        </div>
      </div>
    );
  }

  return (
    <Router>
      <div className="App">
        {/* Header fixo */}
        <Header />
        
        {/* Rotas */}
        <Routes>
          {/* Página inicial */}
          <Route path="/" element={
            <>
              <Hero />
              <Features />
              <LiveSignals />
              <Products />
              <Testimonials />
              <Newsletter />
              <Footer />
            </>
          } />
          
          {/* Blog */}
          <Route path="/blog" element={
            <>
              <Blog />
              <Footer />
            </>
          } />
          
          {/* Artigo individual */}
          <Route path="/blog/:postId" element={
            <>
              <BlogPostDetail />
              <Footer />
            </>
          } />
          
          {/* Produtos premium */}
          <Route path="/produtos" element={
            <>
              <PremiumProducts />
              <Footer />
            </>
          } />
          
          {/* Dashboard */}
          <Route path="/dashboard" element={
            <>
              <Dashboard />
              <Footer />
            </>
          } />
          
          {/* Página 404 */}
          <Route path="*" element={
            <div className="min-h-screen bg-gradient-to-b from-dark-bg to-darker-bg flex items-center justify-center">
              <div className="text-center">
                <div className="text-6xl font-bold text-white mb-4">404</div>
                <div className="text-xl text-gray-300 mb-8">Página não encontrada</div>
                <a 
                  href="/" 
                  className="px-6 py-3 bg-gradient-to-r from-primary-color to-accent-color text-white rounded-xl font-semibold hover:shadow-lg hover:shadow-primary-color/30 transition-all duration-300"
                >
                  Voltar ao Início
                </a>
              </div>
            </div>
          } />
        </Routes>
      </div>
    </Router>
  );
};

export default App;
