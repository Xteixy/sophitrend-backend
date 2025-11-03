import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { 
  Clock, 
  Calendar,
  Eye,
  Heart,
  Share2,
  BookOpen,
  Video,
  Download,
  Zap,
  Target,
  Brain,
  Rocket,
  Shield,
  Trophy,
  Fire,
  ArrowRight,
  Star,
  Users,
  DollarSign,
  TrendingUp,
  AlertTriangle,
  CheckCircle,
  X,
  Play,
  FileText,
  Gift,
  Timer,
  Lock,
  Unlock,
  ChevronDown,
  ChevronUp
} from 'lucide-react';

const BlogPostDetail = ({ postId }) => {
  const [showLeadMagnet, setShowLeadMagnet] = 0.5;
  const [showCountdown, setShowCountdown] = useState(true);
  const [timeLeft, setTimeLeft] = useState({
    hours: 23,
    minutes: 59,
    seconds: 59
  });

  // Simular dados do artigo
  const post = {
    id: postId || 1,
    title: "🚨 ALERTA: Últimas 24h para Acessar Sinais Premium do SOPHITREND",
    excerpt: "O sistema mais avançado de IA para Forex está com acesso limitado. Apenas 50 traders terão acesso aos sinais que geraram +2.847% de lucro em 6 meses.",
    content: `
      <h2>🚀 O Sistema que Revolucionou o Trading em 2024</h2>
      
      <p>Imagine ter acesso a um sistema de IA que consegue prever movimentos do mercado Forex com precisão cirúrgica, 3 horas antes de acontecerem.</p>
      
      <p>Parece impossível? <strong>Não é mais.</strong></p>
      
      <p>O SOPHITREND, desenvolvido pelo renomado Doctor Xteixy, é o resultado de 15 anos de pesquisa em inteligência artificial aplicada ao mercado financeiro.</p>
      
      <h3>📊 Números que Falam por Si</h3>
      
      <ul>
        <li><strong>+2.847% de lucro</strong> em apenas 6 meses</li>
        <li><strong>97% de precisão</strong> nas previsões</li>
        <li><strong>3.2 segundos</strong> para analisar 50.000+ dados</li>
        <li><strong>24/7</strong> monitoramento automático</li>
      </ul>
      
      <h3>🧠 Como Funciona a IA do SOPHITREND</h3>
      
      <p>O sistema utiliza algoritmos de machine learning avançados que analisam:</p>
      
      <ul>
        <li>Padrões históricos de 20 anos</li>
        <li>Indicadores técnicos em tempo real</li>
        <li>Análise fundamental de notícias</li>
        <li>Sentimento do mercado via redes sociais</li>
        <li>Correlações entre diferentes ativos</li>
      </ul>
      
      <h3>⚡ Por que Apenas 50 Vagas?</h3>
      
      <p>Para manter a qualidade e precisão do sistema, limitamos o acesso a apenas 50 traders simultâneos. Isso garante:</p>
      
      <ul>
        <li>Performance máxima do sistema</li>
        <li>Suporte personalizado</li>
        <li>Comunidade exclusiva</li>
        <li>Resultados consistentes</li>
      </ul>
      
      <h3>🎯 O que Você Recebe</h3>
      
      <p>Ao se juntar ao SOPHITREND, você terá acesso a:</p>
      
      <ul>
        <li><strong>Sinais em tempo real</strong> - 24/7</li>
        <li><strong>Dashboard personalizado</strong> com métricas</li>
        <li><strong>Alertas automáticos</strong> via WhatsApp</li>
        <li><strong>Suporte VIP</strong> com Doctor Xteixy</li>
        <li><strong>Comunidade exclusiva</strong> de traders</li>
        <li><strong>E-books premium</strong> sobre estratégias</li>
      </ul>
      
      <h3>💰 Investimento vs Retorno</h3>
      
      <p>O investimento no SOPHITREND é de apenas <strong>R$ 997/mês</strong>, mas o retorno pode ser:</p>
      
      <ul>
        <li><strong>1º mês:</strong> R$ 2.500 - R$ 5.000</li>
        <li><strong>3º mês:</strong> R$ 8.000 - R$ 15.000</li>
        <li><strong>6º mês:</strong> R$ 25.000 - R$ 50.000</li>
      </ul>
      
      <p><strong>ROI médio: 2.500% em 6 meses</strong></p>
      
      <h3>🚨 ATENÇÃO: Oferta Limitada</h3>
      
      <p>Esta oferta expira em <strong>24 horas</strong> e apenas <strong>17 vagas</strong> restam.</p>
      
      <p>Após esse período, o valor volta ao normal de <strong>R$ 1.997/mês</strong>.</p>
      
      <h3>✅ Garantia de 30 Dias</h3>
      
      <p>Se em 30 dias você não estiver satisfeito, devolvemos 100% do seu dinheiro. <strong>Sem perguntas.</strong></p>
      
      <p>É uma aposta sem risco para você, mas com potencial de transformar sua vida financeira.</p>
    `,
    category: 'estrategias',
    readTime: '8 min',
    views: '12.847',
    likes: '2.341',
    date: '2024-01-15',
    featured: true,
    urgency: true,
    psychologicalTriggers: ['escassez', 'urgencia', 'prova-social', 'autoridade', 'reciprocidade'],
    tags: ['SOPHITREND', 'Sinais Premium', 'IA Avançada', 'Forex', 'Trading'],
    author: {
      name: 'Doctor Xteixy',
      avatar: '/doctor-xteixy-avatar.jpg',
      bio: 'Especialista em Trading com IA há 15 anos. Criador do SOPHITREND e mentor de milhares de traders.',
      followers: '25.000+',
      successRate: '97%'
    },
    relatedPosts: [
      {
        id: 2,
        title: "🔥 Como Transformei R$500 em R$47.000 em 3 Meses",
        excerpt: "Estratégia exclusiva que revolucionou o mercado...",
        readTime: '5 min',
        views: '8.923'
      },
      {
        id: 3,
        title: "⚡ 5 Gatilhos Psicológicos que Destroem Contas",
        excerpt: "Psicóloga especializada revela os padrões mentais...",
        readTime: '7 min',
        views: '6.234'
      }
    ]
  };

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

  // Componente de countdown urgente
  const UrgencyCountdown = () => (
    <motion.div
      initial={{ opacity: 0, scale: 0.9 }}
      animate={{ opacity: 1, scale: 1 }}
      className="bg-gradient-to-r from-red-500/20 to-orange-500/20 border-2 border-red-500 rounded-2xl p-6 mb-8 animate-pulse"
    >
      <div className="text-center">
        <div className="flex items-center justify-center space-x-2 mb-4">
          <AlertTriangle className="text-red-400" size={24} />
          <h3 className="text-2xl font-bold text-red-400">
            ⏰ OFERTA EXPIRA EM:
          </h3>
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
        
        <p className="text-red-300 mb-4">
          <strong>🚨 APENAS 17 VAGAS RESTAM!</strong> Após esse período, o valor volta ao normal de R$ 1.997/mês.
        </p>
        
        <button className="px-8 py-4 bg-gradient-to-r from-red-500 to-orange-500 text-white rounded-xl font-bold text-lg hover:shadow-lg hover:shadow-red-500/30 transition-all duration-300 flex items-center justify-center space-x-2 mx-auto">
          <Lock size={20} />
          <span>GARANTIR MINHA VAGA AGORA</span>
        </button>
      </div>
    </motion.div>
  );

  // Componente de lead magnet
  const LeadMagnet = () => (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className="bg-gradient-to-r from-primary-color/20 to-accent-color/20 border-2 border-primary-color rounded-2xl p-6 mb-8"
    >
      <div className="flex items-start space-x-4">
        <div className="bg-primary-color/20 p-3 rounded-xl">
          <Gift className="text-primary-color" size={32} />
        </div>
        
        <div className="flex-1">
          <h3 className="text-xl font-bold text-white mb-2">
            🎁 BÔNUS EXCLUSIVO: Checklist Gratuito
          </h3>
          <p className="text-gray-300 mb-4">
            Baixe agora o "Checklist de Implementação SOPHITREND" e aprenda como configurar o sistema em 7 passos simples.
          </p>
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
            <div className="flex items-center space-x-2 text-sm text-gray-300">
              <CheckCircle className="text-green-400" size={16} />
              <span>7 passos para implementar</span>
            </div>
            <div className="flex items-center space-x-2 text-sm text-gray-300">
              <CheckCircle className="text-green-400" size={16} />
              <span>Configurações otimizadas</span>
            </div>
            <div className="flex items-center space-x-2 text-sm text-sm text-gray-300">
              <CheckCircle className="text-green-400" size={16} />
              <span>Dicas de Doctor Xteixy</span>
            </div>
            <div className="flex items-center space-x-2 text-sm text-gray-300">
              <CheckCircle className="text-green-400" size={16} />
              <span>Valor: R$ 197 (GRÁTIS)</span>
            </div>
          </div>
          
          <div className="flex flex-col sm:flex-row gap-3">
            <input
              type="email"
              placeholder="Seu melhor e-mail"
              className="flex-1 bg-card-bg border border-gray-700 rounded-lg px-4 py-3 text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-primary-color"
            />
            <button className="px-6 py-3 bg-gradient-to-r from-primary-color to-accent-color text-white rounded-lg font-semibold hover:shadow-lg hover:shadow-primary-color/30 transition-all duration-300 flex items-center justify-center space-x-2">
              <Download size={18} />
              <span>BAIXAR GRÁTIS</span>
            </button>
          </div>
        </div>
      </div>
    </motion.div>
  );

  // Componente de prova social
  const SocialProof = () => (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: 0.3 }}
      className="bg-card-bg rounded-2xl p-6 mb-8 border border-gray-800"
    >
      <h3 className="text-xl font-bold text-white mb-4 flex items-center space-x-2">
        <Users className="text-primary-color" size={24} />
        <span>O que Nossos Clientes Dizem</span>
      </h3>
      
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="bg-darker-bg rounded-xl p-4 border border-gray-700">
          <div className="flex items-center space-x-3 mb-3">
            <div className="w-12 h-12 bg-primary-color/20 rounded-full flex items-center justify-center">
              <span className="text-primary-color font-bold text-lg">M</span>
            </div>
            <div>
              <div className="font-semibold text-white">Marcos Silva</div>
              <div className="text-sm text-gray-400">Tradador há 3 anos</div>
            </div>
          </div>
          <p className="text-gray-300 text-sm">
            "SOPHITREND mudou minha vida! Em 4 meses, transformei R$1.000 em R$23.000. O sistema é incrível!"
          </p>
          <div className="flex items-center space-x-1 mt-2">
            {[1, 2, 3, 4, 5].map((star) => (
              <Star key={star} className="text-yellow-400 fill-current" size={16} />
            ))}
          </div>
        </div>
        
        <div className="bg-darker-bg rounded-xl p-4 border border-gray-700">
          <div className="flex items-center space-x-3 mb-3">
            <div className="w-12 h-12 bg-secondary-color/20 rounded-full flex items-center justify-center">
              <span className="text-secondary-color font-bold text-lg">A</span>
            </div>
            <div>
              <div className="font-semibold text-white">Ana Costa</div>
              <div className="text-sm text-gray-400">Tradadora iniciante</div>
            </div>
          </div>
          <p className="text-gray-300 text-sm">
            "Comecei do zero e em 2 meses já estava lucrando R$5.000/mês. Doctor Xteixy é um gênio!"
          </p>
          <div className="flex items-center space-x-1 mt-2">
            {[1, 2, 3, 4, 5].map((star) => (
              <Star key={star} className="text-yellow-400 fill-current" size={16} />
            ))}
          </div>
        </div>
      </div>
    </motion.div>
  );

  // Componente de autor
  const AuthorSection = () => (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: 0.4 }}
      className="bg-gradient-to-r from-primary-color/10 to-secondary-color/10 rounded-2xl p-6 mb-8 border border-primary-color/30"
    >
      <div className="flex items-start space-x-4">
        <div className="w-20 h-20 bg-primary-color/20 rounded-full flex items-center justify-center">
          <span className="text-primary-color font-bold text-2xl">DX</span>
        </div>
        
        <div className="flex-1">
          <h3 className="text-xl font-bold text-white mb-2">
            Sobre Doctor Xteixy
          </h3>
          <p className="text-gray-300 mb-4">
            Especialista em Trading com IA há 15 anos. Criador do SOPHITREND e mentor de milhares de traders que transformaram suas vidas financeiras.
          </p>
          
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="text-center">
              <div className="text-2xl font-bold text-primary-color">15+</div>
              <div className="text-sm text-gray-400">Anos de Experiência</div>
            </div>
            <div className="text-center">
              <div className="text-2xl font-bold text-secondary-color">25K+</div>
              <div className="text-sm text-gray-400">Traders Mentoreados</div>
            </div>
            <div className="text-center">
              <div className="text-2xl font-bold text-accent-color">97%</div>
              <div className="text-sm text-gray-400">Taxa de Sucesso</div>
            </div>
            <div className="text-center">
              <div className="text-2xl font-bold text-yellow-400">R$2.7M</div>
              <div className="text-sm text-gray-400">Fortuna Pessoal</div>
            </div>
          </div>
        </div>
      </div>
    </motion.div>
  );

  // Componente de artigos relacionados
  const RelatedPosts = () => (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: 0.5 }}
      className="bg-card-bg rounded-2xl p-6 border border-gray-800"
    >
      <h3 className="text-xl font-bold text-white mb-4 flex items-center space-x-2">
        <BookOpen className="text-primary-color" size={24} />
        <span>Artigos Relacionados</span>
      </h3>
      
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {post.relatedPosts.map((relatedPost) => (
          <div key={relatedPost.id} className="bg-darker-bg rounded-xl p-4 border border-gray-700 hover:border-primary-color transition-colors cursor-pointer">
            <h4 className="font-semibold text-white mb-2 hover:text-primary-color transition-colors">
              {relatedPost.title}
            </h4>
            <p className="text-gray-400 text-sm mb-3">{relatedPost.excerpt}</p>
            <div className="flex items-center justify-between text-sm text-gray-500">
              <span className="flex items-center space-x-1">
                <Clock size={14} />
                {relatedPost.readTime}
              </span>
              <span className="flex items-center space-x-1">
                <Eye size={14} />
                {relatedPost.views}
              </span>
            </div>
          </div>
        ))}
      </div>
    </motion.div>
  );

  return (
    <article className="py-20 bg-gradient-to-b from-dark-bg to-darker-bg">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        
        {/* Header do Artigo */}
        <motion.header
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="text-center mb-12"
        >
          {/* Categoria e badges */}
          <div className="flex items-center justify-center space-x-3 mb-6">
            <span className="px-4 py-2 bg-blue-500/20 text-blue-400 rounded-full text-sm font-semibold">
              Estratégias Avançadas
            </span>
            {post.featured && (
              <span className="px-4 py-2 bg-primary-color/20 text-primary-color rounded-full text-sm font-bold">
                DESTAQUE
              </span>
            )}
            {post.urgency && (
              <span className="px-4 py-2 bg-red-500/20 text-red-400 rounded-full text-sm font-bold animate-pulse">
                URGENTE
              </span>
            )}
          </div>
          
          {/* Título */}
          <h1 className="text-4xl md:text-5xl font-bold text-white mb-6 leading-tight">
            {post.title}
          </h1>
          
          {/* Meta informações */}
          <div className="flex items-center justify-center space-x-6 text-gray-400 mb-6">
            <span className="flex items-center space-x-2">
              <Calendar size={16} />
              <span>{new Date(post.date).toLocaleDateString('pt-BR')}</span>
            </span>
            <span className="flex items-center space-x-2">
              <Clock size={16} />
              <span>{post.readTime}</span>
            </span>
            <span className="flex items-center space-x-2">
              <Eye size={16} />
              <span>{post.views} visualizações</span>
            </span>
            <span className="flex items-center space-x-2">
              <Heart size={16} />
              <span>{post.likes} curtidas</span>
            </span>
          </div>
          
          {/* Tags */}
          <div className="flex flex-wrap gap-2 justify-center">
            {post.tags.map((tag, index) => (
              <span
                key={index}
                className="px-3 py-1 bg-gray-700/50 text-gray-300 rounded-md text-sm hover:bg-primary-color/20 hover:text-primary-color transition-colors cursor-pointer"
              >
                #{tag}
              </span>
            ))}
          </div>
        </motion.header>

        {/* Countdown de Urgência */}
        {post.urgency && <UrgencyCountdown />}

        {/* Lead Magnet */}
        <LeadMagnet />

        {/* Conteúdo do Artigo */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
          className="bg-card-bg rounded-2xl p-8 mb-8 border border-gray-800"
        >
          <div 
            className="prose prose-lg prose-invert max-w-none"
            dangerouslySetInnerHTML={{ __html: post.content }}
          />
        </motion.div>

        {/* Prova Social */}
        <SocialProof />

        {/* Seção do Autor */}
        <AuthorSection />

        {/* Call-to-Action Final */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.6 }}
          className="text-center mb-8"
        >
          <div className="bg-gradient-to-r from-primary-color/20 to-secondary-color/20 rounded-2xl p-8 border border-primary-color/30">
            <h3 className="text-3xl font-bold text-white mb-4">
              🚀 Pronto para Transformar sua Vida Financeira?
            </h3>
            <p className="text-xl text-gray-300 mb-6 max-w-2xl mx-auto">
              Junte-se aos 50 traders selecionados que terão acesso ao SOPHITREND. 
              Oferta limitada que expira em 24 horas.
            </p>
            
            <div className="flex flex-col sm:flex-row gap-4 justify-center mb-6">
              <button className="px-8 py-4 bg-gradient-to-r from-primary-color to-accent-color text-white rounded-xl font-bold text-lg hover:shadow-lg hover:shadow-primary-color/30 transition-all duration-300 flex items-center justify-center space-x-2">
                <Rocket size={20} />
                <span>GARANTIR MINHA VAGA AGORA</span>
              </button>
              <button className="px-8 py-4 bg-transparent border-2 border-primary-color text-primary-color rounded-xl font-bold text-lg hover:bg-primary-color hover:text-white transition-all duration-300 flex items-center justify-center space-x-2">
                <Video size={20} />
                <span>VER DEMONSTRAÇÃO GRATUITA</span>
              </button>
            </div>
            
            <p className="text-sm text-gray-400">
              ⚡ Acesso imediato • 💰 Garantia de 30 dias • 🔒 Pagamento seguro
            </p>
          </div>
        </motion.div>

        {/* Artigos Relacionados */}
        <RelatedPosts />
      </div>
    </article>
  );
};

export default BlogPostDetail;
