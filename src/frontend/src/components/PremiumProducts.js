import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { 
  Star,
  CheckCircle,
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
  Gift,
  Users,
  DollarSign,
  TrendingUp,
  Calendar,
  Clock,
  Eye,
  Heart,
  ArrowRight,
  ChevronDown,
  ChevronUp
} from 'lucide-react';

const PremiumProducts = () => {
  const [selectedProduct, setSelectedProduct] = useState(null);
  const [showComparison, setShowComparison] = useState(false);

  // Produtos premium disponíveis
  const products = [
    {
      id: 1,
      name: "🚀 SOPHITREND BASIC",
      description: "Sistema de IA para detecção de tendências com sinais básicos",
      price: 497,
      originalPrice: 997,
      discount: 50,
      period: "mês",
      features: [
        "Sinais de tendência em tempo real",
        "Dashboard básico com métricas",
        "Alertas via email",
        "Suporte por email",
        "Acesso à comunidade básica",
        "E-book: Introdução ao Trading"
      ],
      limitations: [
        "Máximo 5 sinais por dia",
        "Sem acesso a estratégias avançadas",
        "Suporte limitado"
      ],
      bestValue: false,
      popular: false,
      urgency: false,
      psychologicalTriggers: ['preco-baixo', 'entrada-facil', 'risco-baixo']
    },
    {
      id: 2,
      name: "🔥 SOPHITREND PRO",
      description: "Sistema completo com estratégias avançadas e suporte VIP",
      price: 997,
      originalPrice: 1997,
      discount: 50,
      period: "mês",
      features: [
        "Sinais ilimitados 24/7",
        "Dashboard avançado com IA",
        "Alertas WhatsApp + Email",
        "Suporte VIP prioritário",
        "Comunidade exclusiva",
        "E-books premium (R$ 500)",
        "Webinars semanais",
        "Estratégias personalizadas",
        "Análise de portfólio",
        "Mentoria mensal"
      ],
      limitations: [],
      bestValue: true,
      popular: true,
      urgency: true,
      psychologicalTriggers: ['escassez', 'urgencia', 'prova-social', 'autoridade', 'valor-alto']
    },
    {
      id: 3,
      name: "💎 SOPHITREND ELITE",
      description: "Experiência completa com mentoria personalizada 1:1",
      price: 1997,
      originalPrice: 3997,
      discount: 50,
      period: "mês",
      features: [
        "Tudo do PRO +",
        "Mentoria personalizada 1:1",
        "Estratégias exclusivas",
        "Suporte 24/7 via WhatsApp",
        "Acesso antecipado a novos recursos",
        "Consultoria de portfólio",
        "Sessões de coaching semanais",
        "Certificado de especialista",
        "Invite para eventos exclusivos"
      ],
      limitations: [],
      bestValue: false,
      popular: false,
      urgency: false,
      psychologicalTriggers: ['exclusividade', 'luxo', 'status', 'autoridade']
    }
  ];

  // Componente de produto individual
  const ProductCard = ({ product, index }) => (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: index * 0.1 }}
      className={`relative bg-gradient-to-br from-card-bg to-darker-bg rounded-2xl p-8 border-2 transition-all duration-300 hover:scale-105 ${
        product.bestValue 
          ? 'border-primary-color shadow-lg shadow-primary-color/30' 
          : 'border-gray-800 hover:border-primary-color/50'
      }`}
    >
      {/* Badges */}
      <div className="absolute -top-4 left-1/2 transform -translate-x-1/2">
        {product.bestValue && (
          <span className="bg-gradient-to-r from-primary-color to-accent-color text-white px-6 py-2 rounded-full text-sm font-bold shadow-lg">
            🏆 MELHOR VALOR
          </span>
        )}
        {product.popular && (
          <span className="bg-gradient-to-r from-secondary-color to-orange-400 text-white px-6 py-2 rounded-full text-sm font-bold shadow-lg">
            🔥 MAIS POPULAR
          </span>
        )}
        {product.urgency && (
          <span className="bg-red-500 text-white px-4 py-2 rounded-full text-sm font-bold animate-pulse">
            ⏰ URGENTE
          </span>
        )}
      </div>

      {/* Header */}
      <div className="text-center mb-8">
        <h3 className="text-2xl font-bold text-white mb-3">{product.name}</h3>
        <p className="text-gray-300 mb-6">{product.description}</p>
        
        {/* Preço */}
        <div className="mb-6">
          <div className="flex items-center justify-center space-x-3 mb-2">
            <span className="text-4xl font-bold text-white">R$ {product.price}</span>
            <span className="text-gray-400">/{product.period}</span>
          </div>
          <div className="flex items-center justify-center space-x-3">
            <span className="text-lg text-gray-400 line-through">R$ {product.originalPrice}</span>
            <span className="bg-green-500 text-white px-3 py-1 rounded-full text-sm font-bold">
              -{product.discount}%
            </span>
          </div>
        </div>

        {/* Oferta limitada */}
        {product.urgency && (
          <div className="bg-red-500/20 border border-red-500 rounded-xl p-4 mb-6">
            <div className="flex items-center justify-center space-x-2 mb-2">
              <Timer className="text-red-400" size={20} />
              <span className="text-red-400 font-bold">OFERTA LIMITADA</span>
            </div>
            <p className="text-red-300 text-sm">
              🚨 Apenas 25 vagas restam! Após esse período, o valor volta ao normal.
            </p>
          </div>
        )}
      </div>

      {/* Features */}
      <div className="space-y-3 mb-8">
        <h4 className="font-semibold text-white mb-4 flex items-center space-x-2">
          <CheckCircle className="text-green-400" size={20} />
          <span>O que você recebe:</span>
        </h4>
        {product.features.map((feature, featureIndex) => (
          <div key={featureIndex} className="flex items-start space-x-3">
            <CheckCircle className="text-green-400 mt-1 flex-shrink-0" size={16} />
            <span className="text-gray-300 text-sm">{feature}</span>
          </div>
        ))}
      </div>

      {/* Limitações */}
      {product.limitations.length > 0 && (
        <div className="space-y-3 mb-8">
          <h4 className="font-semibold text-white mb-4 flex items-center space-x-2">
            <X className="text-red-400" size={20} />
            <span>Limitações:</span>
          </h4>
          {product.limitations.map((limitation, limitationIndex) => (
            <div key={limitationIndex} className="flex items-start space-x-3">
              <X className="text-red-400 mt-1 flex-shrink-0" size={16} />
              <span className="text-gray-400 text-sm">{limitation}</span>
            </div>
          ))}
        </div>
      )}

      {/* CTA */}
      <div className="text-center">
        <button 
          onClick={() => setSelectedProduct(product)}
          className={`w-full py-4 rounded-xl font-bold text-lg transition-all duration-300 flex items-center justify-center space-x-2 ${
            product.bestValue
              ? 'bg-gradient-to-r from-primary-color to-accent-color text-white hover:shadow-lg hover:shadow-primary-color/30'
              : 'bg-transparent border-2 border-primary-color text-primary-color hover:bg-primary-color hover:text-white'
          }`}
        >
          <Lock size={20} />
          <span>ESCOLHER PLANO</span>
        </button>
        
        {product.urgency && (
          <p className="text-xs text-gray-400 mt-2">
            ⚡ Acesso imediato • 💰 Garantia de 30 dias • 🔒 Pagamento seguro
          </p>
        )}
      </div>
    </motion.div>
  );

  // Componente de modal de produto
  const ProductModal = () => (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      exit={{ opacity: 0 }}
      className="fixed inset-0 bg-black/80 flex items-center justify-center p-4 z-50"
      onClick={() => setSelectedProduct(null)}
    >
      <motion.div
        initial={{ scale: 0.8, y: 50 }}
        animate={{ scale: 1, y: 0 }}
        className="bg-gradient-to-br from-card-bg to-darker-bg rounded-2xl p-8 max-w-4xl w-full border border-primary-color/30 relative max-h-[90vh] overflow-y-auto"
        onClick={(e) => e.stopPropagation()}
      >
        {/* Botão fechar */}
        <button
          onClick={() => setSelectedProduct(null)}
          className="absolute top-4 right-4 text-gray-400 hover:text-white transition-colors"
        >
          <X size={24} />
        </button>

        {selectedProduct && (
          <>
            {/* Header */}
            <div className="text-center mb-8">
              <h2 className="text-3xl font-bold text-white mb-4">{selectedProduct.name}</h2>
              <p className="text-xl text-gray-300">{selectedProduct.description}</p>
            </div>

            {/* Preço e oferta */}
            <div className="bg-gradient-to-r from-primary-color/20 to-accent-color/20 rounded-2xl p-6 mb-8 border border-primary-color/30">
              <div className="text-center">
                <div className="flex items-center justify-center space-x-4 mb-4">
                  <div className="text-5xl font-bold text-white">R$ {selectedProduct.price}</div>
                  <div className="text-right">
                    <div className="text-2xl text-gray-400 line-through">R$ {selectedProduct.originalPrice}</div>
                    <div className="bg-green-500 text-white px-4 py-2 rounded-full text-lg font-bold">
                      -{selectedProduct.discount}% OFF
                    </div>
                  </div>
                </div>
                
                {selectedProduct.urgency && (
                  <div className="bg-red-500/20 border border-red-500 rounded-xl p-4 mb-4">
                    <div className="flex items-center justify-center space-x-2 mb-2">
                      <AlertTriangle className="text-red-400" size={20} />
                      <span className="text-red-400 font-bold">OFERTA LIMITADA</span>
                    </div>
                    <p className="text-red-300">
                      🚨 Apenas 25 vagas restam! Após esse período, o valor volta ao normal de R$ {selectedProduct.originalPrice}.
                    </p>
                  </div>
                )}
                
                <p className="text-gray-300">
                  <strong>Período:</strong> {selectedProduct.period} • <strong>Cancelamento:</strong> A qualquer momento
                </p>
              </div>
            </div>

            {/* Features detalhadas */}
            <div className="grid grid-cols-1 md:grid-cols-2 gap-8 mb-8">
              <div>
                <h3 className="text-xl font-bold text-white mb-4 flex items-center space-x-2">
                  <CheckCircle className="text-green-400" size={24} />
                  <span>Incluído no Plano</span>
                </h3>
                <div className="space-y-3">
                  {selectedProduct.features.map((feature, index) => (
                    <div key={index} className="flex items-start space-x-3">
                      <CheckCircle className="text-green-400 mt-1 flex-shrink-0" size={16} />
                      <span className="text-gray-300">{feature}</span>
                    </div>
                  ))}
                </div>
              </div>
              
              <div>
                <h3 className="text-xl font-bold text-white mb-4 flex items-center space-x-2">
                  <Shield className="text-blue-400" size={24} />
                  <span>Garantias</span>
                </h3>
                <div className="space-y-3">
                  <div className="flex items-start space-x-3">
                    <CheckCircle className="text-green-400 mt-1 flex-shrink-0" size={16} />
                    <span className="text-gray-300">Garantia de 30 dias ou seu dinheiro de volta</span>
                  </div>
                  <div className="flex items-start space-x-3">
                    <CheckCircle className="text-green-400 mt-1 flex-shrink-0" size={16} />
                    <span className="text-gray-300">Suporte técnico ilimitado</span>
                  </div>
                  <div className="flex items-start space-x-3">
                    <CheckCircle className="text-green-400 mt-1 flex-shrink-0" size={16} />
                    <span className="text-gray-300">Atualizações gratuitas para sempre</span>
                  </div>
                  <div className="flex items-start space-x-3">
                    <CheckCircle className="text-green-400 mt-1 flex-shrink-0" size={16} />
                    <span className="text-gray-300">Acesso vitalício ao conteúdo</span>
                  </div>
                </div>
              </div>
            </div>

            {/* CTA final */}
            <div className="text-center">
              <div className="bg-gradient-to-r from-primary-color/20 to-secondary-color/20 rounded-2xl p-6 border border-primary-color/30 mb-6">
                <h3 className="text-2xl font-bold text-white mb-4">
                  🚀 Pronto para Transformar sua Vida Financeira?
                </h3>
                <p className="text-gray-300 mb-6">
                  Junte-se aos traders selecionados que já estão lucrando com o SOPHITREND. 
                  Oferta limitada que pode expirar a qualquer momento.
                </p>
                
                <div className="flex flex-col sm:flex-row gap-4 justify-center">
                  <button className="px-8 py-4 bg-gradient-to-r from-primary-color to-accent-color text-white rounded-xl font-bold text-lg hover:shadow-lg hover:shadow-primary-color/30 transition-all duration-300 flex items-center justify-center space-x-2">
                    <Lock size={20} />
                    <span>GARANTIR MINHA VAGA AGORA</span>
                  </button>
                  <button className="px-8 py-4 bg-transparent border-2 border-primary-color text-primary-color rounded-xl font-bold text-lg hover:bg-primary-color hover:text-white transition-all duration-300 flex items-center justify-center space-x-2">
                    <Play size={20} />
                    <span>VER DEMONSTRAÇÃO</span>
                  </button>
                </div>
                
                <p className="text-sm text-gray-400 mt-4">
                  ⚡ Acesso imediato • 💰 Garantia de 30 dias • 🔒 Pagamento seguro • 📱 Suporte 24/7
                </p>
              </div>
            </div>
          </>
        )}
      </motion.div>
    </motion.div>
  );

  return (
    <section className="py-20 bg-gradient-to-b from-dark-bg to-darker-bg">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        {/* Header */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="text-center mb-16"
        >
          <div className="inline-flex items-center space-x-2 bg-primary-color/20 text-primary-color px-4 py-2 rounded-full text-sm font-semibold mb-6">
            <Trophy size={16} />
            <span>PRODUTOS PREMIUM</span>
          </div>
          
          <h2 className="text-4xl md:text-5xl font-bold text-white mb-6">
            Escolha o Plano <span className="text-transparent bg-clip-text bg-gradient-to-r from-primary-color to-accent-color">Perfeito</span> para Você
          </h2>
          
          <p className="text-xl text-gray-300 max-w-3xl mx-auto leading-relaxed">
            Do iniciante ao trader avançado, temos o plano ideal para cada nível. 
            Todos incluem acesso ao sistema SOPHITREND com garantia de 30 dias.
          </p>
        </motion.div>

        {/* Grid de produtos */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
          className="grid grid-cols-1 md:grid-cols-3 gap-8 mb-16"
        >
          {products.map((product, index) => (
            <ProductCard key={product.id} product={product} index={index} />
          ))}
        </motion.div>

        {/* Comparação de planos */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.4 }}
          className="text-center mb-16"
        >
          <button
            onClick={() => setShowComparison(!showComparison)}
            className="px-8 py-4 bg-transparent border-2 border-primary-color text-primary-color rounded-xl font-bold hover:bg-primary-color hover:text-white transition-all duration-300 flex items-center justify-center space-x-2 mx-auto"
          >
            {showComparison ? <ChevronUp size={20} /> : <ChevronDown size={20} />}
            <span>{showComparison ? 'OCULTAR' : 'VER'} COMPARAÇÃO DETALHADA</span>
          </button>
        </motion.div>

        {/* Tabela de comparação */}
        {showComparison && (
          <motion.div
            initial={{ opacity: 0, height: 0 }}
            animate={{ opacity: 1, height: 'auto' }}
            exit={{ opacity: 0, height: 0 }}
            className="bg-card-bg rounded-2xl p-8 border border-gray-800 mb-16 overflow-x-auto"
          >
            <h3 className="text-2xl font-bold text-white mb-8 text-center">
              📊 Comparação Detalhada dos Planos
            </h3>
            
            <table className="w-full">
              <thead>
                <tr className="border-b border-gray-700">
                  <th className="text-left py-4 px-4 text-gray-300">Recurso</th>
                  {products.map((product) => (
                    <th key={product.id} className="text-center py-4 px-4 text-white">
                      {product.name}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                <tr className="border-b border-gray-700">
                  <td className="py-4 px-4 text-gray-300">Preço Mensal</td>
                  {products.map((product) => (
                    <td key={product.id} className="text-center py-4 px-4">
                      <div className="text-white font-bold">R$ {product.price}</div>
                      <div className="text-gray-400 text-sm line-through">R$ {product.originalPrice}</div>
                    </td>
                  ))}
                </tr>
                <tr className="border-b border-gray-700">
                  <td className="py-4 px-4 text-gray-300">Sinais por Dia</td>
                  <td className="text-center py-4 px-4 text-gray-300">5</td>
                  <td className="text-center py-4 px-4 text-green-400 font-bold">Ilimitados</td>
                  <td className="text-center py-4 px-4 text-green-400 font-bold">Ilimitados</td>
                </tr>
                <tr className="border-b border-gray-700">
                  <td className="py-4 px-4 text-gray-300">Suporte</td>
                  <td className="text-center py-4 px-4 text-gray-300">Email</td>
                  <td className="text-center py-4 px-4 text-green-400 font-bold">WhatsApp + Email</td>
                  <td className="text-center py-4 px-4 text-green-400 font-bold">24/7 WhatsApp</td>
                </tr>
                <tr className="border-b border-gray-700">
                  <td className="py-4 px-4 text-gray-300">Mentoria</td>
                  <td className="text-center py-4 px-4 text-red-400">Não</td>
                  <td className="text-center py-4 px-4 text-green-400 font-bold">Mensal</td>
                  <td className="text-center py-4 px-4 text-green-400 font-bold">Semanal 1:1</td>
                </tr>
                <tr className="border-b border-gray-700">
                  <td className="py-4 px-4 text-gray-300">E-books Inclusos</td>
                  <td className="text-center py-4 px-4 text-gray-300">1</td>
                  <td className="text-center py-4 px-4 text-green-400 font-bold">5</td>
                  <td className="text-center py-4 px-4 text-green-400 font-bold">Todos</td>
                </tr>
                <tr className="border-b border-gray-700">
                  <td className="py-4 px-4 text-gray-300">Webinars</td>
                  <td className="text-center py-4 px-4 text-red-400">Não</td>
                  <td className="text-center py-4 px-4 text-green-400 font-bold">Semanais</td>
                  <td className="text-center py-4 px-4 text-green-400 font-bold">Exclusivos</td>
                </tr>
                <tr>
                  <td className="py-4 px-4 text-gray-300">Garantia</td>
                  {products.map((product) => (
                    <td key={product.id} className="text-center py-4 px-4 text-green-400 font-bold">
                      30 dias
                    </td>
                  ))}
                </tr>
              </tbody>
            </table>
          </motion.div>
        )}

        {/* FAQ */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.6 }}
          className="bg-card-bg rounded-2xl p-8 border border-gray-800 mb-16"
        >
          <h3 className="text-2xl font-bold text-white mb-8 text-center">
            ❓ Perguntas Frequentes
          </h3>
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            <div>
              <h4 className="font-semibold text-white mb-3">🤔 Como funciona a garantia?</h4>
              <p className="text-gray-300 text-sm">
                Se em 30 dias você não estiver satisfeito, devolvemos 100% do seu dinheiro. Sem perguntas, sem complicações.
              </p>
            </div>
            
            <div>
              <h4 className="font-semibold text-white mb-3">⚡ Quando tenho acesso?</h4>
              <p className="text-gray-300 text-sm">
                Acesso imediato após a confirmação do pagamento. Você recebe login e senha por email em até 5 minutos.
              </p>
            </div>
            
            <div>
              <h4 className="font-semibold text-white mb-3">📱 Posso cancelar quando quiser?</h4>
              <p className="text-gray-300 text-sm">
                Sim! Você pode cancelar a qualquer momento através do seu painel ou entrando em contato conosco.
              </p>
            </div>
            
            <div>
              <h4 className="font-semibold text-white mb-3">🎯 Funciona para iniciantes?</h4>
              <p className="text-gray-300 text-sm">
                Perfeitamente! O sistema é intuitivo e inclui tutoriais completos para traders de todos os níveis.
              </p>
            </div>
          </div>
        </motion.div>

        {/* Call-to-Action final */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.8 }}
          className="text-center"
        >
          <div className="bg-gradient-to-r from-primary-color/20 to-secondary-color/20 rounded-2xl p-8 border border-primary-color/30">
            <h3 className="text-3xl font-bold text-white mb-4">
              🚀 Pronto para Começar sua Jornada?
            </h3>
            <p className="text-xl text-gray-300 mb-6 max-w-2xl mx-auto">
              Escolha o plano ideal para você e comece a lucrar com o SOPHITREND hoje mesmo. 
              Oferta limitada com desconto de 50% que pode expirar a qualquer momento.
            </p>
            
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <button 
                onClick={() => setSelectedProduct(products[1])}
                className="px-8 py-4 bg-gradient-to-r from-primary-color to-accent-color text-white rounded-xl font-bold text-lg hover:shadow-lg hover:shadow-primary-color/30 transition-all duration-300 flex items-center justify-center space-x-2"
              >
                <Rocket size={20} />
                <span>ESCOLHER PLANO PRO (RECOMENDADO)</span>
              </button>
              <button className="px-8 py-4 bg-transparent border-2 border-primary-color text-primary-color rounded-xl font-bold text-lg hover:bg-primary-color hover:text-white transition-all duration-300 flex items-center justify-center space-x-2">
                <Play size={20} />
                <span>VER DEMONSTRAÇÃO GRATUITA</span>
              </button>
            </div>
            
            <p className="text-sm text-gray-400 mt-4">
              ⚡ Acesso imediato • 💰 Garantia de 30 dias • 🔒 Pagamento seguro • 📱 Suporte 24/7
            </p>
          </div>
        </motion.div>
      </div>

      {/* Modal de produto */}
      {selectedProduct && <ProductModal />}
    </section>
  );
};

export default PremiumProducts;
