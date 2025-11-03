import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { 
  Clock, 
  TrendingUp, 
  DollarSign, 
  Users, 
  Star, 
  ArrowRight,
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
  Fire
} from 'lucide-react';

const Blog = () => {
  const [selectedCategory, setSelectedCategory] = useState('todos');
  const [searchTerm, setSearchTerm] = useState('');

  // Categorias do blog com gatilhos psicológicos
  const categories = [
    { id: 'todos', name: 'Todos os Artigos', icon: BookOpen, count: 45 },
    { id: 'estrategias', name: 'Estratégias Avançadas', icon: Target, count: 12 },
    { id: 'psicologia', name: 'Psicologia do Trading', icon: Brain, count: 8 },
    { id: 'casos-sucesso', name: 'Casos de Sucesso', icon: Trophy, count: 15 },
    { id: 'dicas-rapidas', name: 'Dicas Rápidas', icon: Zap, count: 10 }
  ];

  // Artigos do blog com gatilhos psicológicos
  const blogPosts = [
    {
      id: 1,
      title: "🚨 ALERTA: Últimas 24h para Acessar Sinais Premium do SOPHITREND",
      excerpt: "O sistema mais avançado de IA para Forex está com acesso limitado. Apenas 50 traders terão acesso aos sinais que geraram +2.847% de lucro em 6 meses.",
      category: 'estrategias',
      readTime: '5 min',
      views: '12.847',
      likes: '2.341',
      date: '2024-01-15',
      featured: true,
      urgency: true,
      psychologicalTriggers: ['escassez', 'urgencia', 'prova-social', 'autoridade'],
      tags: ['SOPHITREND', 'Sinais Premium', 'IA Avançada', 'Forex']
    },
    {
      id: 2,
      title: "🔥 REVELADO: Como Doctor Xteixy Transformou R$500 em R$47.000 em 3 Meses",
      excerpt: "Estratégia exclusiva que revolucionou o mercado. Descubra os 7 passos que ninguém te contou sobre trading automatizado com IA.",
      category: 'casos-sucesso',
      readTime: '8 min',
      views: '8.923',
      likes: '1.567',
      date: '2024-01-14',
      featured: true,
      urgency: false,
      psychologicalTriggers: ['prova-social', 'autoridade', 'curiosidade'],
      tags: ['Casos de Sucesso', 'Doctor Xteixy', 'Trading Automatizado', 'IA']
    },
    {
      id: 3,
      title: "⚡ 5 Gatilhos Psicológicos que Fazem Traders Perderem Dinheiro (e Como Evitar)",
      excerpt: "Psicóloga especializada em trading revela os padrões mentais que destroem contas. Inclui teste gratuito para identificar seus pontos fracos.",
      category: 'psicologia',
      readTime: '12 min',
      views: '6.234',
      likes: '987',
      date: '2024-01-13',
      featured: false,
      urgency: false,
      psychologicalTriggers: ['autoridade', 'curiosidade', 'reciprocidade'],
      tags: ['Psicologia', 'Trading', 'Gatilhos Mentais', 'Teste Gratuito']
    },
    {
      id: 4,
      title: "🎯 Estratégia SOPHITREND: Como Identificar Tendências 3 Horas Antes do Mercado",
      excerpt: "Algoritmo de IA que detecta padrões invisíveis. Inclui checklist gratuito para implementar hoje mesmo.",
      category: 'estrategias',
      readTime: '7 min',
      views: '9.456',
      likes: '1.234',
      date: '2024-01-12',
      featured: false,
      urgency: false,
      psychologicalTriggers: ['autoridade', 'reciprocidade', 'especificidade'],
      tags: ['SOPHITREND', 'Tendências', 'IA', 'Checklist Gratuito']
    },
    {
      id: 5,
      title: "💎 EXCLUSIVO: Lista dos 12 Melhores Pares Forex para 2024 (Baseado em IA)",
      excerpt: "Análise de 50.000+ dados históricos revela as combinações mais lucrativas. Download gratuito da planilha de análise.",
      category: 'dicas-rapidas',
      readTime: '6 min',
      views: '7.123',
      likes: '1.089',
      date: '2024-01-11',
      featured: false,
      urgency: false,
      psychologicalTriggers: ['exclusividade', 'reciprocidade', 'especificidade'],
      tags: ['Pares Forex', '2024', 'IA', 'Planilha Gratuita']
    },
    {
      id: 6,
      title: "🚨 ATENÇÃO: Sistema SOPHITREND com 97% de Precisão - Vagas Limitadas",
      excerpt: "Apenas 25 traders terão acesso ao sistema que prevê movimentos com precisão cirúrgica. Inscrições fecham em 48h.",
      category: 'estrategias',
      readTime: '4 min',
      views: '15.678',
      likes: '3.456',
      date: '2024-01-10',
      featured: true,
      urgency: true,
      psychologicalTriggers: ['escassez', 'urgencia', 'prova-social', 'autoridade'],
      tags: ['SOPHITREND', '97% Precisão', 'Vagas Limitadas', 'Sistema Exclusivo']
    },
    {
      id: 7,
      title: "📊 Como Doctor Xteixy Criou um Império de R$2.7 Milhões com Trading",
      excerpt: "História completa de como um trader comum se tornou milionário. Inclui 10 lições que mudaram tudo.",
      category: 'casos-sucesso',
      readTime: '15 min',
      views: '11.234',
      likes: '2.123',
      date: '2024-01-09',
      featured: false,
      urgency: false,
      psychologicalTriggers: ['prova-social', 'autoridade', 'inspiracao'],
      tags: ['Doctor Xteixy', 'Milionário', 'Trading', 'Lições']
    },
    {
      id: 8,
      title: "🧠 Neurociência do Trading: Como seu Cérebro Sabota seus Lucros",
      excerpt: "Pesquisa inédita revela por que 90% dos traders perdem dinheiro. Inclui exercícios para reprogramar sua mente.",
      category: 'psicologia',
      readTime: '10 min',
      views: '5.678',
      likes: '876',
      date: '2024-01-08',
      featured: false,
      urgency: false,
      psychologicalTriggers: ['autoridade', 'curiosidade', 'especificidade'],
      tags: ['Neurociência', 'Trading', 'Cérebro', 'Exercícios']
    }
  ];

  // Filtrar artigos
  const filteredPosts = blogPosts.filter(post => {
    const matchesCategory = selectedCategory === 'todos' || post.category === selectedCategory;
    const matchesSearch = post.title.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         post.excerpt.toLowerCase().includes(searchTerm.toLowerCase());
    return matchesCategory && matchesSearch;
  });

  // Componente de artigo individual
  const BlogPost = ({ post, index }) => (
    <motion.article
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: index * 0.1 }}
      className={`bg-gradient-to-br from-card-bg to-darker-bg rounded-2xl p-6 border border-gray-800 hover:border-primary-color transition-all duration-300 hover:shadow-lg hover:shadow-primary-color/20 ${
        post.featured ? 'ring-2 ring-primary-color' : ''
      } ${post.urgency ? 'ring-2 ring-red-500 animate-pulse' : ''}`}
    >
      {/* Header do artigo */}
      <div className="flex items-start justify-between mb-4">
        <div className="flex items-center space-x-2">
          <span className={`px-3 py-1 rounded-full text-xs font-semibold ${
            post.category === 'estrategias' ? 'bg-blue-500/20 text-blue-400' :
            post.category === 'psicologia' ? 'bg-purple-500/20 text-purple-400' :
            post.category === 'casos-sucesso' ? 'bg-green-500/20 text-green-400' :
            post.category === 'dicas-rapidas' ? 'bg-orange-500/20 text-orange-400' :
            'bg-gray-500/20 text-gray-400'
          }`}>
            {categories.find(cat => cat.id === post.category)?.name}
          </span>
          {post.featured && (
            <span className="px-2 py-1 bg-primary-color/20 text-primary-color rounded-full text-xs font-bold">
              DESTAQUE
            </span>
          )}
          {post.urgency && (
            <span className="px-2 py-1 bg-red-500/20 text-red-400 rounded-full text-xs font-bold animate-pulse">
              URGENTE
            </span>
          )}
        </div>
        <div className="flex items-center space-x-3 text-gray-400 text-sm">
          <span className="flex items-center space-x-1">
            <Eye size={16} />
            {post.views}
          </span>
          <span className="flex items-center space-x-1">
            <Heart size={16} />
            {post.likes}
          </span>
        </div>
      </div>

      {/* Título e excerpt */}
      <h3 className="text-xl font-bold text-white mb-3 leading-tight hover:text-primary-color transition-colors cursor-pointer">
        {post.title}
      </h3>
      <p className="text-gray-300 mb-4 leading-relaxed">
        {post.excerpt}
      </p>

      {/* Tags */}
      <div className="flex flex-wrap gap-2 mb-4">
        {post.tags.map((tag, tagIndex) => (
          <span
            key={tagIndex}
            className="px-2 py-1 bg-gray-700/50 text-gray-300 rounded-md text-xs hover:bg-primary-color/20 hover:text-primary-color transition-colors cursor-pointer"
          >
            #{tag}
          </span>
        ))}
      </div>

      {/* Footer do artigo */}
      <div className="flex items-center justify-between">
        <div className="flex items-center space-x-4 text-sm text-gray-400">
          <span className="flex items-center space-x-1">
            <Calendar size={16} />
            {new Date(post.date).toLocaleDateString('pt-BR')}
          </span>
          <span className="flex items-center space-x-1">
            <Clock size={16} />
            {post.readTime}
          </span>
        </div>
        
        <div className="flex items-center space-x-2">
          <button className="p-2 text-gray-400 hover:text-primary-color transition-colors">
            <Share2 size={16} />
          </button>
          <button className="px-4 py-2 bg-gradient-to-r from-primary-color to-accent-color text-white rounded-lg font-semibold hover:shadow-lg hover:shadow-primary-color/30 transition-all duration-300 flex items-center space-x-2">
            <span>Ler Artigo</span>
            <ArrowRight size={16} />
          </button>
        </div>
      </div>

      {/* Gatilhos psicológicos */}
      {post.psychologicalTriggers.length > 0 && (
        <div className="mt-4 pt-4 border-t border-gray-700">
          <div className="flex items-center space-x-2 text-xs text-gray-400">
            <Brain size={14} />
            <span>Gatilhos: {post.psychologicalTriggers.join(', ')}</span>
          </div>
        </div>
      )}
    </motion.article>
  );

  return (
    <section className="py-20 bg-gradient-to-b from-dark-bg to-darker-bg">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        {/* Header do Blog */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="text-center mb-16"
        >
          <div className="inline-flex items-center space-x-2 bg-primary-color/20 text-primary-color px-4 py-2 rounded-full text-sm font-semibold mb-6">
            <BookOpen size={16} />
            <span>BLOG DOCTOR XTEIXY</span>
          </div>
          
          <h2 className="text-4xl md:text-5xl font-bold text-white mb-6">
            Conteúdo que <span className="text-transparent bg-clip-text bg-gradient-to-r from-primary-color to-accent-color">Prende Clientes</span> e <span className="text-transparent bg-clip-text bg-gradient-to-r from-secondary-color to-orange-400">Aumenta Vendas</span>
          </h2>
          
          <p className="text-xl text-gray-300 max-w-3xl mx-auto leading-relaxed">
            Artigos estrategicamente criados com gatilhos psicológicos para converter visitantes em clientes pagantes. 
            Conteúdo de alto valor que posiciona Doctor Xteixy como autoridade no mercado.
          </p>
        </motion.div>

        {/* Estatísticas do Blog */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
          className="grid grid-cols-2 md:grid-cols-4 gap-6 mb-12"
        >
          <div className="bg-card-bg rounded-xl p-6 text-center border border-gray-800">
            <div className="text-3xl font-bold text-primary-color mb-2">45+</div>
            <div className="text-gray-300">Artigos Publicados</div>
          </div>
          <div className="bg-card-bg rounded-xl p-6 text-center border border-gray-800">
            <div className="text-3xl font-bold text-secondary-color mb-2">150K+</div>
            <div className="text-gray-300">Visualizações</div>
          </div>
          <div className="bg-card-bg rounded-xl p-6 text-center border border-gray-800">
            <div className="text-3xl font-bold text-accent-color mb-2">25K+</div>
            <div className="text-gray-300">Leitores Engajados</div>
          </div>
          <div className="bg-card-bg rounded-xl p-6 text-center border border-gray-800">
            <div className="text-3xl font-bold text-yellow-400 mb-2">97%</div>
            <div className="text-gray-300">Taxa de Conversão</div>
          </div>
        </motion.div>

        {/* Filtros e Busca */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3 }}
          className="mb-12"
        >
          {/* Barra de busca */}
          <div className="relative mb-8">
            <input
              type="text"
              placeholder="Buscar artigos por palavra-chave..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="w-full bg-card-bg border border-gray-700 rounded-xl px-6 py-4 text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-primary-color focus:border-transparent"
            />
            <div className="absolute right-4 top-1/2 transform -translate-y-1/2 text-gray-400">
              <BookOpen size={20} />
            </div>
          </div>

          {/* Categorias */}
          <div className="flex flex-wrap gap-3 justify-center">
            {categories.map((category) => (
              <button
                key={category.id}
                onClick={() => setSelectedCategory(category.id)}
                className={`flex items-center space-x-2 px-6 py-3 rounded-xl font-semibold transition-all duration-300 ${
                  selectedCategory === category.id
                    ? 'bg-primary-color text-white shadow-lg shadow-primary-color/30'
                    : 'bg-card-bg text-gray-300 hover:bg-gray-700 hover:text-white border border-gray-700'
                }`}
              >
                <category.icon size={18} />
                <span>{category.name}</span>
                <span className="bg-white/20 px-2 py-1 rounded-full text-xs">
                  {category.count}
                </span>
              </button>
            ))}
          </div>
        </motion.div>

        {/* Grid de Artigos */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.4 }}
          className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8"
        >
          {filteredPosts.map((post, index) => (
            <BlogPost key={post.id} post={post} index={index} />
          ))}
        </motion.div>

        {/* Call-to-Action */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.6 }}
          className="text-center mt-16"
        >
          <div className="bg-gradient-to-r from-primary-color/20 to-secondary-color/20 rounded-2xl p-8 border border-primary-color/30">
            <h3 className="text-2xl font-bold text-white mb-4">
              🚀 Quer Mais Conteúdo Exclusivo?
            </h3>
            <p className="text-gray-300 mb-6 max-w-2xl mx-auto">
              Junte-se a 25.000+ traders que recebem conteúdo premium semanalmente. 
              Acesso antecipado a estratégias, casos de sucesso e dicas exclusivas.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <button className="px-8 py-4 bg-gradient-to-r from-primary-color to-accent-color text-white rounded-xl font-bold hover:shadow-lg hover:shadow-primary-color/30 transition-all duration-300 flex items-center justify-center space-x-2">
                <Rocket size={20} />
                <span>Receber Conteúdo Premium</span>
              </button>
              <button className="px-8 py-4 bg-transparent border-2 border-primary-color text-primary-color rounded-xl font-bold hover:bg-primary-color hover:text-white transition-all duration-300 flex items-center justify-center space-x-2">
                <Video size={20} />
                <span>Assistir Webinar Gratuito</span>
              </button>
            </div>
          </div>
        </motion.div>
      </div>
    </section>
  );
};

export default Blog;
