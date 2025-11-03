import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { Link, useLocation } from 'react-router-dom';
import { 
  Menu, 
  X, 
  TrendingUp, 
  Brain, 
  Zap,
  BookOpen,
  Trophy,
  User,
  LogIn,
  ArrowRight
} from 'lucide-react';

const Header = () => {
  const [isMenuOpen, setIsMenuOpen] = useState(false);
  const [isScrolled, setIsScrolled] = useState(false);
  const location = useLocation();

  // Detectar scroll para mudar estilo do header
  useEffect(() => {
    const handleScroll = () => {
      setIsScrolled(window.scrollY > 50);
    };

    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  // Fechar menu ao mudar de rota
  useEffect(() => {
    setIsMenuOpen(false);
  }, [location]);

  // Navegação principal
  const navigation = [
    { name: 'Início', href: '/', icon: TrendingUp },
    { name: 'Blog', href: '/blog', icon: BookOpen },
    { name: 'Produtos', href: '/produtos', icon: Trophy },
    { name: 'Dashboard', href: '/dashboard', icon: User }
  ];

  // Navegação mobile
  const mobileNavigation = [
    { name: 'Início', href: '/', icon: TrendingUp, description: 'Página principal' },
    { name: 'Blog', href: '/blog', icon: BookOpen, description: 'Artigos e estratégias' },
    { name: 'Produtos', href: '/produtos', icon: Trophy, description: 'Planos premium' },
    { name: 'Dashboard', href: '/dashboard', icon: User, description: 'Área do cliente' }
  ];

  return (
    <header className={`fixed top-0 left-0 right-0 z-50 transition-all duration-300 ${
      isScrolled 
        ? 'bg-dark-bg/95 backdrop-blur-md border-b border-gray-800' 
        : 'bg-transparent'
    }`}>
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16 lg:h-20">
          
          {/* Logo */}
          <Link to="/" className="flex items-center space-x-3 group">
            <div className="w-10 h-10 bg-gradient-to-r from-primary-color to-accent-color rounded-xl flex items-center justify-center group-hover:scale-110 transition-transform duration-300">
              <Brain className="text-white" size={24} />
            </div>
            <div>
              <div className="text-xl font-bold text-white group-hover:text-primary-color transition-colors">
                SOPHITREND
              </div>
              <div className="text-xs text-gray-400">by Doctor Xteixy</div>
            </div>
          </Link>

          {/* Navegação desktop */}
          <nav className="hidden lg:flex items-center space-x-8">
            {navigation.map((item) => (
              <Link
                key={item.name}
                to={item.href}
                className={`flex items-center space-x-2 px-4 py-2 rounded-lg font-medium transition-all duration-300 ${
                  location.pathname === item.href
                    ? 'text-primary-color bg-primary-color/10'
                    : 'text-gray-300 hover:text-white hover:bg-gray-800/50'
                }`}
              >
                <item.icon size={18} />
                <span>{item.name}</span>
              </Link>
            ))}
          </nav>

          {/* Botões de ação desktop */}
          <div className="hidden lg:flex items-center space-x-4">
            <Link
              to="/dashboard"
              className="flex items-center space-x-2 px-4 py-2 text-gray-300 hover:text-white transition-colors"
            >
              <LogIn size={18} />
              <span>Entrar</span>
            </Link>
            
            <Link
              to="/produtos"
              className="flex items-center space-x-2 px-6 py-3 bg-gradient-to-r from-primary-color to-accent-color text-white rounded-xl font-semibold hover:shadow-lg hover:shadow-primary-color/30 transition-all duration-300"
            >
              <span>Começar Agora</span>
              <ArrowRight size={18} />
            </Link>
          </div>

          {/* Botão menu mobile */}
          <button
            onClick={() => setIsMenuOpen(!isMenuOpen)}
            className="lg:hidden p-2 text-gray-300 hover:text-white transition-colors"
          >
            {isMenuOpen ? <X size={24} /> : <Menu size={24} />}
          </button>
        </div>
      </div>

      {/* Menu mobile */}
      <AnimatePresence>
        {isMenuOpen && (
          <motion.div
            initial={{ opacity: 0, height: 0 }}
            animate={{ opacity: 1, height: 'auto' }}
            exit={{ opacity: 0, height: 0 }}
            className="lg:hidden bg-dark-bg/95 backdrop-blur-md border-t border-gray-800 overflow-hidden"
          >
            <div className="px-4 py-6 space-y-4">
              {/* Navegação mobile */}
              {mobileNavigation.map((item) => (
                <Link
                  key={item.name}
                  to={item.href}
                  className={`flex items-start space-x-4 p-4 rounded-xl transition-all duration-300 ${
                    location.pathname === item.href
                      ? 'bg-primary-color/10 border border-primary-color/30'
                      : 'hover:bg-gray-800/50'
                  }`}
                >
                  <div className={`p-2 rounded-lg ${
                    location.pathname === item.href
                      ? 'bg-primary-color/20 text-primary-color'
                      : 'bg-gray-700/50 text-gray-400'
                  }`}>
                    <item.icon size={20} />
                  </div>
                  <div className="flex-1">
                    <div className={`font-semibold ${
                      location.pathname === item.href ? 'text-primary-color' : 'text-white'
                    }`}>
                      {item.name}
                    </div>
                    <div className="text-sm text-gray-400">{item.description}</div>
                  </div>
                </Link>
              ))}

              {/* Separador */}
              <div className="border-t border-gray-700 pt-4">
                <div className="text-xs text-gray-500 uppercase tracking-wider mb-4">
                  Ações Rápidas
                </div>
                
                {/* Botões de ação mobile */}
                <div className="space-y-3">
                  <Link
                    to="/dashboard"
                    className="flex items-center justify-center space-x-2 w-full px-4 py-3 bg-gray-800/50 text-gray-300 rounded-lg hover:bg-gray-700/50 transition-colors"
                  >
                    <LogIn size={18} />
                    <span>Entrar no Dashboard</span>
                  </Link>
                  
                  <Link
                    to="/produtos"
                    className="flex items-center justify-center space-x-2 w-full px-4 py-3 bg-gradient-to-r from-primary-color to-accent-color text-white rounded-lg font-semibold hover:shadow-lg hover:shadow-primary-color/30 transition-all duration-300"
                  >
                    <span>Ver Produtos Premium</span>
                    <ArrowRight size={18} />
                  </Link>
                </div>
              </div>

              {/* Informações de contato */}
              <div className="border-t border-gray-700 pt-4">
                <div className="text-xs text-gray-500 uppercase tracking-wider mb-4">
                  Suporte
                </div>
                
                <div className="space-y-2 text-sm text-gray-400">
                  <div className="flex items-center space-x-2">
                    <Zap size={16} />
                    <span>WhatsApp: +55 (11) 99999-9999</span>
                  </div>
                  <div className="flex items-center space-x-2">
                    <Brain size={16} />
                    <span>Email: contato@doctorxteixy.com</span>
                  </div>
                </div>
              </div>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </header>
  );
};

export default Header;
