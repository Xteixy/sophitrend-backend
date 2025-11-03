import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { 
  Mail,
  Gift,
  CheckCircle,
  Clock,
  Users,
  TrendingUp,
  DollarSign,
  Star,
  ArrowRight,
  X,
  Lock,
  Unlock,
  Zap,
  Target,
  Brain,
  Rocket,
  Shield,
  Trophy,
  Fire,
  AlertTriangle,
  Timer,
  Download,
  Play,
  FileText,
  Calendar,
  Eye,
  Heart
} from 'lucide-react';

const Newsletter = () => {
  const [email, setEmail] = useState('');
  const [showPopup, setShowPopup] = useState(false);
  const [selectedLeadMagnet, setSelectedLeadMagnet] = useState(null);
  const [timeLeft, setTimeLeft] = useState({
    hours: 23,
    minutes: 59,
    seconds: 59
  });

  // Lead magnets disponíveis
  const leadMagnets = [
    {
      id: 1,
      title: "🎯 Checklist SOPHITREND - 7 Passos para Implementar",
      description: "Guia passo a passo para configurar o sistema em 7 passos simples. Inclui configurações otimizadas e dicas exclusivas de Doctor Xteixy.",
      value: "R$ 197",
      free: true,
      icon: Target,
      features: [
        "7 passos para implementar",
        "Configurações otimizadas",
        "Dicas de Doctor Xteixy",
        "Checklist imprimível",
        "Acesso vitalício"
      ],
      urgency: true,
      psychologicalTriggers: ['escassez', 'urgencia', 'reciprocidade', 'especificidade']
    },
    {
      id: 2,
      title: "🧠 E-book: Psicologia do Trading - Como Controlar suas Emoções",
      description: "Psicóloga especializada revela os padrões mentais que destroem contas e como reprogramar sua mente para o sucesso.",
      value: "R$ 297",
      free: true,
      icon: Brain,
      features: [
        "Padrões mentais destrutivos",
        "Técnicas de controle emocional",
        "Exercícios práticos",
        "Teste de perfil psicológico",
        "Estratégias de mindfulness"
      ],
      urgency: false,
      psychologicalTriggers: ['autoridade', 'reciprocidade', 'curiosidade']
    },
    {
      id: 3,
      title: "📊 Planilha: Top 12 Pares Forex para 2024 (Baseado em IA)",
      description: "Análise de 50.000+ dados históricos revela as combinações mais lucrativas. Inclui métricas de risco e retorno.",
      value: "R$ 147",
      free: true,
      icon: TrendingUp,
      features: [
        "12 pares mais lucrativos",
        "Análise de risco/retorno",
        "Métricas de volatilidade",
        "Timing de entrada",
        "Planilha Excel editável"
      ],
      urgency: false,
      psychologicalTriggers: ['exclusividade', 'reciprocidade', 'especificidade']
    },
    {
      id: 4,
      title: "⚡ Webinar: Estratégias SOPHITREND em Ação",
      description: "Demonstração ao vivo de como o sistema identifica oportunidades 3 horas antes do mercado. Inclui Q&A exclusivo.",
      value: "R$ 397",
      free: true,
      icon: Play,
      features: [
        "Demonstração ao vivo",
        "Q&A exclusivo",
        "Estratégias práticas",
        "Gravação disponível",
        "Certificado de participação"
      ],
      urgency: true,
      psychologicalTriggers: ['escassez', 'urgencia', 'exclusividade', 'autoridade']
    }
  ];

  // Countdown timer
  useEffect(() => {
    const timer = setInterval(() => {
      setTimeLeft(prev => {
        if (prev.seconds > 0) {
          return { ...prev, seconds: prev.seconds - 1 };
        } else if (prev.minutes > 0) {
          return { ...prev, minutes: prev.minutes - 1, seconds: 59 };
        } else if (prev.hours > 0) {
          return { hours: prev.hours - 1, minutes: 59, seconds: 59 };
        } else {
          return { hours: 0, minutes: 0, seconds: 0 };
        }
      });
    }, 1000);

    return () => clearInterval(timer);
  }, []);

  // Mostrar popup após 5 segundos
  useEffect(() => {
    const timer = setTimeout(() => {
      setShowPopup(true);
    }, 5000);

    return () => clearTimeout(timer);
  }, []);

  // Componente de popup de newsletter
  const NewsletterPopup = () => (
    <AnimatePresence>
      {showPopup && (
        <motion.div
          initial={{ opacity: 0, scale: 0.8 }}
          animate={{ opacity: 1, scale: 1 }}
          exit={{ opacity: 0, scale: 0.8 }}
          className="fixed inset-0 bg-black/80 flex items-center justify-center p-4 z-50"
          onClick={() => setShowPopup(false)}
        >
          <motion.div
            initial={{ y: 50 }}
            animate={{ y: 0 }}
            className="bg-gradient-to-br from-card-bg to-darker-bg rounded-2xl p-8 max-w-2xl w-full border border-primary-color/30 relative"
            onClick={(e) => e.stopPropagation()}
          >
            {/* Botão fechar */}
            <button
              onClick={() => setShowPopup(false)}
              className="absolute top-4 right-4 text-gray-400 hover:text-white transition-colors"
            >
              <X size={24} />
            </button>

            {/* Header */}
            <div className="text-center mb-6">
              <div className="inline-flex items-center space-x-2 bg-primary-color/20 text-primary-color px-4 py-2 rounded-full text-sm font-semibold mb-4">
                <Mail size={16} />
                <span>NEWSLETTER EXCLUSIVA</span>
              </div>
              
              <h2 className="text-3xl font-bold text-white mb-4">
                🚀 Quer Acesso Antecipado aos Sinais SOPHITREND?
              </h2>
              
              <p className="text-lg text-gray-300">
                Junte-se a 25.000+ traders que recebem conteúdo premium semanalmente e têm acesso antecipado a estratégias exclusivas.
              </p>
            </div>

            {/* Countdown de urgência */}
            <div className="bg-gradient-to-r from-red-500/20 to-orange-500/20 border border-red-500 rounded-xl p-4 mb-6">
              <div className="text-center">
                <div className="flex items-center justify-center space-x-2 mb-3">
                  <Timer className="text-red-400" size={20} />
                  <span className="text-red-400 font-semibold">OFERTA EXPIRA EM:</span>
                </div>
                
                <div className="flex justify-center space-x-3 mb-3">
                  <div className="bg-red-500 text-white rounded-lg p-3 min-w-[60px]">
                    <div className="text-xl font-bold">{timeLeft.hours.toString().padStart(2, '0')}</div>
                    <div className="text-xs">HORAS</div>
                  </div>
                  <div className="bg-red-500 text-white rounded-lg p-3 min-w-[60px]">
                    <div className="text-xl font-bold">{timeLeft.minutes.toString().padStart(2, '0')}</div>
                    <div className="text-xs">MINUTOS</div>
                  </div>
                  <div className="bg-red-500 text-white rounded-lg p-3 min-w-[60px]">
                    <div className="text-xl font-bold">{timeLeft.seconds.toString().padStart(2, '0')}</div>
                    <div className="text-xs">SEGUNDOS</div>
                  </div>
                </div>
                
                <p className="text-red-300 text-sm">
                  <strong>🎁 BÔNUS EXCLUSIVO:</strong> Primeiros 100 inscritos ganham acesso ao webinar "SOPHITREND em Ação" (valor: R$ 397)
                </p>
              </div>
            </div>

            {/* Formulário */}
            <div className="mb-6">
              <div className="flex flex-col sm:flex-row gap-3">
                <input
                  type="email"
                  placeholder="Seu melhor e-mail"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  className="flex-1 bg-card-bg border border-gray-700 rounded-lg px-4 py-3 text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-primary-color"
                />
                <button 
                  onClick={() => setSelectedLeadMagnet(leadMagnets[0])}
                  className="px-6 py-3 bg-gradient-to-r from-primary-color to-accent-color text-white rounded-lg font-semibold hover:shadow-lg hover:shadow-primary-color/30 transition-all duration-300 flex items-center justify-center space-x-2"
                >
                  <Rocket size={18} />
                  <span>QUERO ACESSO</span>
                </button>
              </div>
              
              <p className="text-xs text-gray-400 mt-2 text-center">
                🔒 Seus dados estão seguros • 📧 Sem spam • 🚫 Cancelar a qualquer momento
              </p>
            </div>

            {/* Estatísticas */}
            <div className="grid grid-cols-3 gap-4 text-center">
              <div>
                <div className="text-2xl font-bold text-primary-color">25K+</div>
                <div className="text-sm text-gray-400">Traders</div>
              </div>
              <div>
                <div className="text-2xl font-bold text-secondary-color">97%</div>
                <div className="text-sm text-gray-400">Taxa de Sucesso</div>
              </div>
              <div>
                <div className="text-2xl font-bold text-accent-color">24/7</div>
                <div className="text-sm text-gray-400">Sinais</div>
              </div>
            </div>
          </motion.div>
        </motion.div>
      )}
    </AnimatePresence>
  );

  // Componente de seleção de lead magnet
  const LeadMagnetSelector = () => (
    <AnimatePresence>
      {selectedLeadMagnet && (
        <motion.div
          initial={{ opacity: 0, scale: 0.8 }}
          animate={{ opacity: 1, scale: 1 }}
          exit={{ opacity: 0, scale: 0.8 }}
          className="fixed inset-0 bg-black/80 flex items-center justify-center p-4 z-50"
          onClick={() => setSelectedLeadMagnet(null)}
        >
          <motion.div
            initial={{ y: 50 }}
            animate={{ y: 0 }}
            className="bg-gradient-to-br from-card-bg to-darker-bg rounded-2xl p-8 max-w-4xl w-full border border-primary-color/30 relative"
            onClick={(e) => e.stopPropagation()}
          >
            {/* Botão fechar */}
            <button
              onClick={() => setSelectedLeadMagnet(null)}
              className="absolute top-4 right-4 text-gray-400 hover:text-white transition-colors"
            >
              <X size={24} />
            </button>

            {/* Header */}
            <div className="text-center mb-8">
              <h2 className="text-3xl font-bold text-white mb-4">
                🎁 Escolha seu Bônus Exclusivo
              </h2>
              <p className="text-lg text-gray-300">
                Todos os bônus são <strong>100% GRATUITOS</strong> para membros da newsletter. Escolha o que mais combina com você!
              </p>
            </div>

            {/* Grid de lead magnets */}
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-8">
              {leadMagnets.map((magnet) => (
                <motion.div
                  key={magnet.id}
                  whileHover={{ scale: 1.02 }}
                  className={`bg-gradient-to-br from-card-bg to-darker-bg rounded-xl p-6 border-2 cursor-pointer transition-all duration-300 ${
                    selectedLeadMagnet.id === magnet.id
                      ? 'border-primary-color shadow-lg shadow-primary-color/30'
                      : 'border-gray-700 hover:border-primary-color/50'
                  }`}
                  onClick={() => setSelectedLeadMagnet(magnet)}
                >
                  {/* Header do magnet */}
                  <div className="flex items-start space-x-4 mb-4">
                    <div className="bg-primary-color/20 p-3 rounded-xl">
                      <magnet.icon className="text-primary-color" size={24} />
                    </div>
                    <div className="flex-1">
                      <h3 className="font-bold text-white mb-2">{magnet.title}</h3>
                      <p className="text-gray-300 text-sm">{magnet.description}</p>
                    </div>
                  </div>

                  {/* Features */}
                  <div className="space-y-2 mb-4">
                    {magnet.features.map((feature, index) => (
                      <div key={index} className="flex items-center space-x-2 text-sm text-gray-300">
                        <CheckCircle className="text-green-400" size={16} />
                        <span>{feature}</span>
                      </div>
                    ))}
                  </div>

                  {/* Footer */}
                  <div className="flex items-center justify-between">
                    <div className="text-sm text-gray-400">
                      <span className="line-through">{magnet.value}</span>
                      <span className="text-green-400 font-bold ml-2">GRÁTIS</span>
                    </div>
                    {magnet.urgency && (
                      <span className="px-2 py-1 bg-red-500/20 text-red-400 rounded-full text-xs font-bold animate-pulse">
                        URGENTE
                      </span>
                    )}
                  </div>
                </motion.div>
              ))}
            </div>

            {/* Formulário final */}
            <div className="text-center">
              <h3 className="text-xl font-bold text-white mb-4">
                🚀 Pronto para Receber seu Bônus?
              </h3>
              <p className="text-gray-300 mb-6">
                Digite seu e-mail abaixo e receba <strong>{selectedLeadMagnet.title}</strong> instantaneamente!
              </p>
              
              <div className="flex flex-col sm:flex-row gap-3 max-w-md mx-auto">
                <input
                  type="email"
                  placeholder="Seu melhor e-mail"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  className="flex-1 bg-card-bg border border-gray-700 rounded-lg px-4 py-3 text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-primary-color"
                />
                <button className="px-6 py-3 bg-gradient-to-r from-primary-color to-accent-color text-white rounded-lg font-semibold hover:shadow-lg hover:shadow-primary-color/30 transition-all duration-300 flex items-center justify-center space-x-2">
                  <Download size={18} />
                  <span>BAIXAR GRÁTIS</span>
                </button>
              </div>
              
              <p className="text-xs text-gray-400 mt-3">
                ⚡ Entrega instantânea • 🔒 Dados seguros • 📧 Newsletter premium
              </p>
            </div>
          </motion.div>
        </motion.div>
      )}
    </AnimatePresence>
  );

  // Componente principal de newsletter
  const NewsletterSection = () => (
    <section className="py-20 bg-gradient-to-b from-dark-bg to-darker-bg">
      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
        
        {/* Header */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="text-center mb-16"
        >
          <div className="inline-flex items-center space-x-2 bg-primary-color/20 text-primary-color px-4 py-2 rounded-full text-sm font-semibold mb-6">
            <Mail size={16} />
            <span>NEWSLETTER PREMIUM</span>
          </div>
          
          <h2 className="text-4xl md:text-5xl font-bold text-white mb-6">
            🚀 Acesso Antecipado aos <span className="text-transparent bg-clip-text bg-gradient-to-r from-primary-color to-accent-color">Sinais SOPHITREND</span>
          </h2>
          
          <p className="text-xl text-gray-300 max-w-3xl mx-auto leading-relaxed">
            Junte-se a 25.000+ traders que recebem conteúdo premium semanalmente e têm acesso exclusivo a estratégias que geraram +2.847% de lucro em 6 meses.
          </p>
        </motion.div>

        {/* Estatísticas */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
          className="grid grid-cols-2 md:grid-cols-4 gap-6 mb-12"
        >
          <div className="bg-card-bg rounded-xl p-6 text-center border border-gray-800">
            <div className="text-3xl font-bold text-primary-color mb-2">25K+</div>
            <div className="text-gray-300">Traders Inscritos</div>
          </div>
          <div className="bg-card-bg rounded-xl p-6 text-center border border-gray-800">
            <div className="text-3xl font-bold text-secondary-color mb-2">97%</div>
            <div className="text-gray-300">Taxa de Sucesso</div>
          </div>
          <div className="bg-card-bg rounded-xl p-6 text-center border border-gray-800">
            <div className="text-3xl font-bold text-accent-color mb-2">24/7</div>
            <div className="text-gray-300">Sinais em Tempo Real</div>
          </div>
          <div className="bg-card-bg rounded-xl p-6 text-center border border-gray-800">
            <div className="text-3xl font-bold text-yellow-400 mb-2">R$2.7M</div>
            <div className="text-gray-300">Fortuna Gerada</div>
          </div>
        </motion.div>

        {/* Oferta principal */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3 }}
          className="bg-gradient-to-r from-primary-color/20 to-secondary-color/20 rounded-2xl p-8 border border-primary-color/30 mb-12"
        >
          <div className="text-center mb-8">
            <h3 className="text-3xl font-bold text-white mb-4">
              🎁 BÔNUS EXCLUSIVO: Checklist SOPHITREND
            </h3>
            <p className="text-xl text-gray-300 max-w-2xl mx-auto">
              Baixe agora o "Checklist de Implementação SOPHITREND" e aprenda como configurar o sistema em 7 passos simples. 
              <strong>Valor: R$ 197 - HOJE GRÁTIS!</strong>
            </p>
          </div>

          {/* Countdown */}
          <div className="bg-gradient-to-r from-red-500/20 to-orange-500/20 border border-red-500 rounded-xl p-6 mb-8">
            <div className="text-center">
              <div className="flex items-center justify-center space-x-2 mb-4">
                <Timer className="text-red-400" size={24} />
                <h4 className="text-xl font-bold text-red-400">
                  ⏰ OFERTA EXPIRA EM:
                </h4>
              </div>
              
              <div className="flex justify-center space-x-4 mb-4">
                <div className="bg-red-500 text-white rounded-lg p-4 min-w-[80px]">
                  <div className="text-2xl font-bold">{timeLeft.hours.toString().padStart(2, '0')}</div>
                  <div className="text-xs">HORAS</div>
                </div>
                <div className="bg-red-500 text-white rounded-lg p-4 min-w-[80px]">
                  <div className="text-2xl font-bold">{timeLeft.minutes.toString().padStart(2, '0')}</div>
                  <div className="text-xs">MINUTOS</div>
                </div>
                <div className="bg-red-500 text-white rounded-lg p-4 min-w-[80px]">
                  <div className="text-2xl font-bold">{timeLeft.seconds.toString().padStart(2, '0')}</div>
                  <div className="text-xs">SEGUNDOS</div>
                </div>
              </div>
              
              <p className="text-red-300">
                <strong>🚨 APENAS 100 DOWNLOADS GRATUITOS!</strong> Após esse período, o valor volta ao normal de R$ 197.
              </p>
            </div>
          </div>

          {/* Formulário */}
          <div className="max-w-2xl mx-auto">
            <div className="flex flex-col sm:flex-row gap-4 mb-4">
              <input
                type="email"
                placeholder="Seu melhor e-mail"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                className="flex-1 bg-card-bg border border-gray-700 rounded-lg px-6 py-4 text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-primary-color text-lg"
              />
              <button 
                onClick={() => setSelectedLeadMagnet(leadMagnets[0])}
                className="px-8 py-4 bg-gradient-to-r from-primary-color to-accent-color text-white rounded-lg font-bold text-lg hover:shadow-lg hover:shadow-primary-color/30 transition-all duration-300 flex items-center justify-center space-x-2"
              >
                <Download size={20} />
                <span>BAIXAR GRÁTIS</span>
              </button>
            </div>
            
            <p className="text-sm text-gray-400 text-center">
              🔒 Seus dados estão seguros • 📧 Sem spam • 🚫 Cancelar a qualquer momento • ⚡ Entrega instantânea
            </p>
          </div>
        </motion.div>

        {/* Benefícios */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.4 }}
          className="grid grid-cols-1 md:grid-cols-3 gap-8 mb-12"
        >
          <div className="bg-card-bg rounded-xl p-6 border border-gray-800 text-center">
            <div className="bg-primary-color/20 w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4">
              <Zap className="text-primary-color" size={32} />
            </div>
            <h3 className="text-xl font-bold text-white mb-3">Acesso Antecipado</h3>
            <p className="text-gray-300">
              Seja o primeiro a receber estratégias exclusivas e sinais premium antes de todo mundo.
            </p>
          </div>
          
          <div className="bg-card-bg rounded-xl p-6 border border-gray-800 text-center">
            <div className="bg-secondary-color/20 w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4">
              <Target className="text-secondary-color" size={32} />
            </div>
            <h3 className="text-xl font-bold text-white mb-3">Conteúdo Personalizado</h3>
            <p className="text-gray-300">
              Receba artigos, vídeos e dicas baseados no seu perfil de trader e objetivos.
            </p>
          </div>
          
          <div className="bg-card-bg rounded-xl p-6 border border-gray-800 text-center">
            <div className="bg-accent-color/20 w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4">
              <Users className="text-accent-color" size={32} />
            </div>
            <h3 className="text-xl font-bold text-white mb-3">Comunidade Exclusiva</h3>
            <p className="text-gray-300">
              Acesso a grupo VIP com outros traders e suporte direto do Doctor Xteixy.
            </p>
          </div>
        </motion.div>

        {/* Call-to-Action */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.5 }}
          className="text-center"
        >
          <div className="bg-gradient-to-r from-primary-color/10 to-secondary-color/10 rounded-2xl p-8 border border-primary-color/30">
            <h3 className="text-2xl font-bold text-white mb-4">
              🚀 Quer Mais Conteúdo Exclusivo?
            </h3>
            <p className="text-gray-300 mb-6 max-w-2xl mx-auto">
              Junte-se agora e receba semanalmente estratégias avançadas, casos de sucesso e dicas exclusivas que ninguém mais tem acesso.
            </p>
            <button 
              onClick={() => setShowPopup(true)}
              className="px-8 py-4 bg-gradient-to-r from-primary-color to-accent-color text-white rounded-xl font-bold hover:shadow-lg hover:shadow-primary-color/30 transition-all duration-300 flex items-center justify-center space-x-2 mx-auto"
            >
              <Rocket size={20} />
              <span>QUERO ME INSCREVER AGORA</span>
            </button>
          </div>
        </motion.div>
      </div>
    </section>
  );

  return (
    <>
      <NewsletterSection />
      <NewsletterPopup />
      <LeadMagnetSelector />
    </>
  );
};

export default Newsletter;
