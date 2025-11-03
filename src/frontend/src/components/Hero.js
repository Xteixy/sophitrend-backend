import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { TrendingUp, Brain, Zap, Shield, ArrowRight } from 'lucide-react';

const Hero = () => {
  const [email, setEmail] = useState('');
  const [isSubmitting, setIsSubmitting] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsSubmitting(true);
    
    // Simula envio
    setTimeout(() => {
      setIsSubmitting(false);
      alert('Inscrição realizada com sucesso! Você receberá sinais exclusivos em breve.');
      setEmail('');
    }, 2000);
  };

  return (
    <section className="hero">
      <div className="hero-background">
        <div className="hero-particles"></div>
      </div>
      
      <div className="container">
        <div className="hero-content">
          <motion.div 
            className="hero-text"
            initial={{ opacity: 0, y: 50 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8 }}
          >
            <div className="hero-badge">
              <Brain className="badge-icon" />
              <span>IA Avançada em Tempo Real</span>
            </div>
            
            <h1 className="hero-title">
              Revolucione seu Trading com
              <span className="gradient-text"> SOPHITREND AI</span>
            </h1>
            
            <p className="hero-description">
              O sistema de inteligência artificial mais avançado do mercado forex. 
              Detecta tendências predominantes 24/7 usando algoritmos de machine learning 
              e computação quântica para maximizar seus lucros.
            </p>
            
            <div className="hero-stats">
              <div className="stat-item">
                <div className="stat-number">98.7%</div>
                <div className="stat-label">Taxa de Acerto</div>
              </div>
              <div className="stat-item">
                <div className="stat-number">24/7</div>
                <div className="stat-label">Monitoramento</div>
              </div>
              <div className="stat-item">
                <div className="stat-number">7</div>
                <div className="stat-label">Pares Major</div>
              </div>
            </div>
            
            <form onSubmit={handleSubmit} className="hero-form">
              <div className="form-group">
                <input
                  type="email"
                  placeholder="Seu email para receber sinais exclusivos"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  required
                  className="email-input"
                />
                <button 
                  type="submit" 
                  className="submit-btn"
                  disabled={isSubmitting}
                >
                  {isSubmitting ? (
                    <div className="loading-dots">
                      <span></span>
                      <span></span>
                      <span></span>
                    </div>
                  ) : (
                    <>
                      Receber Sinais Grátis
                      <ArrowRight className="btn-icon" />
                    </>
                  )}
                </button>
              </div>
              <p className="form-note">
                🎁 <strong>Bônus:</strong> E-book "Estratégias Forex Avançadas" + 7 dias de sinais premium
              </p>
            </form>
          </motion.div>
          
          <motion.div 
            className="hero-visual"
            initial={{ opacity: 0, x: 50 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.8, delay: 0.2 }}
          >
            <div className="trading-dashboard">
              <div className="dashboard-header">
                <div className="dashboard-title">
                  <TrendingUp className="dashboard-icon" />
                  <span>SOPHITREND AI</span>
                </div>
                <div className="dashboard-status">
                  <div className="status-dot"></div>
                  <span>LIVE</span>
                </div>
              </div>
              
              <div className="dashboard-content">
                <div className="signal-card">
                  <div className="signal-header">
                    <span className="signal-pair">EUR/USD</span>
                    <span className="signal-type buy">BUY</span>
                  </div>
                  <div className="signal-details">
                    <div className="signal-price">1.0875</div>
                    <div className="signal-confidence">Confiança: 94.2%</div>
                  </div>
                  <div className="signal-indicators">
                    <div className="indicator">
                      <span>RSI:</span>
                      <span className="value">32.1</span>
                    </div>
                    <div className="indicator">
                      <span>MACD:</span>
                      <span className="value positive">+0.0012</span>
                    </div>
                  </div>
                </div>
                
                <div className="market-overview">
                  <div className="overview-title">Visão Geral do Mercado</div>
                  <div className="overview-items">
                    <div className="overview-item bullish">
                      <span>EUR/USD</span>
                      <span className="trend">↗️ +0.45%</span>
                    </div>
                    <div className="overview-item bearish">
                      <span>GBP/USD</span>
                      <span className="trend">↘️ -0.23%</span>
                    </div>
                    <div className="overview-item bullish">
                      <span>USD/JPY</span>
                      <span className="trend">↗️ +0.67%</span>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </motion.div>
        </div>
      </div>
      
      <div className="hero-scroll">
        <div className="scroll-indicator">
          <div className="scroll-arrow"></div>
          <span>Role para descobrir mais</span>
        </div>
      </div>
    </section>
  );
};

export default Hero;
