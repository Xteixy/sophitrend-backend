# 🚀 SOPHITREND - Sistema de Autenticação Supabase
# Login, registro, gerenciamento de usuários

import os
import logging
from typing import Dict, Optional, List
from dataclasses import dataclass
from datetime import datetime, timedelta
import jwt
import hashlib
import secrets

logger = logging.getLogger(__name__)

@dataclass
class User:
    id: str
    email: str
    username: Optional[str]
    full_name: Optional[str]
    avatar_url: Optional[str]
    is_premium: bool
    subscription_tier: str
    created_at: datetime
    last_login: datetime
    preferences: Dict
    api_keys: List[str]
    is_active: bool
    email_verified: bool

@dataclass
class AuthSession:
    user_id: str
    access_token: str
    refresh_token: str
    expires_at: datetime
    created_at: datetime

class SupabaseAuth:
    def __init__(self):
        # Configurações do Supabase
        self.supabase_url = os.getenv('SUPABASE_URL', '')
        self.supabase_anon_key = os.getenv('SUPABASE_ANON_KEY', '')
        self.supabase_service_key = os.getenv('SUPABASE_SERVICE_KEY', '')
        
        # JWT settings
        self.jwt_secret = os.getenv('JWT_SECRET', 'your-super-secret-key-here')
        self.jwt_algorithm = 'HS256'
        self.access_token_expiry = timedelta(hours=1)
        self.refresh_token_expiry = timedelta(days=30)
        
        # Rate limiting
        self.login_attempts = {}
        self.max_login_attempts = 5
        self.lockout_duration = timedelta(minutes=15)
        
        # Cache de usuários
        self.user_cache = {}
        self.cache_ttl = timedelta(minutes=10)
        
        logger.info("🔐 Sistema de autenticação Supabase inicializado")
    
    def register_user(self, email: str, password: str, username: str = None, full_name: str = None) -> Dict:
        """Registra novo usuário"""
        try:
            # Validações
            if not self._validate_email(email):
                return {"success": False, "error": "Email inválido"}
            
            if not self._validate_password(password):
                return {"success": False, "error": "Senha deve ter pelo menos 8 caracteres"}
            
            if username and not self._validate_username(username):
                return {"success": False, "error": "Username deve ter 3-20 caracteres alfanuméricos"}
            
            # Verifica se usuário já existe
            if self._user_exists(email):
                return {"success": False, "error": "Usuário já existe"}
            
            # Hash da senha
            password_hash = self._hash_password(password)
            
            # Cria usuário
            user_data = {
                "email": email,
                "password_hash": password_hash,
                "username": username,
                "full_name": full_name,
                "created_at": datetime.now().isoformat(),
                "is_premium": False,
                "subscription_tier": "free",
                "is_active": True,
                "email_verified": False,
                "preferences": {},
                "api_keys": []
            }
            
            # Em produção, salvaria no Supabase
            user_id = self._generate_user_id()
            user_data["id"] = user_id
            
            # Simula criação no banco
            self._create_user_in_db(user_data)
            
            # Gera tokens
            access_token = self._generate_access_token(user_id)
            refresh_token = self._generate_refresh_token(user_id)
            
            # Envia email de verificação (simulado)
            self._send_verification_email(email)
            
            logger.info(f"✅ Usuário registrado: {email}")
            
            return {
                "success": True,
                "user_id": user_id,
                "access_token": access_token,
                "refresh_token": refresh_token,
                "message": "Usuário registrado com sucesso"
            }
            
        except Exception as e:
            logger.error(f"❌ Erro no registro: {e}")
            return {"success": False, "error": "Erro interno no servidor"}
    
    def login_user(self, email: str, password: str) -> Dict:
        """Autentica usuário"""
        try:
            # Verifica rate limiting
            if self._is_rate_limited(email):
                return {"success": False, "error": "Muitas tentativas. Tente novamente em 15 minutos"}
            
            # Busca usuário
            user = self._get_user_by_email(email)
            if not user:
                self._increment_login_attempts(email)
                return {"success": False, "error": "Credenciais inválidas"}
            
            # Verifica se usuário está ativo
            if not user.is_active:
                return {"success": False, "error": "Conta desativada"}
            
            # Verifica senha
            if not self._verify_password(password, user.password_hash):
                self._increment_login_attempts(email)
                return {"success": False, "error": "Credenciais inválidas"}
            
            # Reset login attempts
            self._reset_login_attempts(email)
            
            # Atualiza último login
            self._update_last_login(user.id)
            
            # Gera tokens
            access_token = self._generate_access_token(user.id)
            refresh_token = self._generate_refresh_token(user.id)
            
            # Cria sessão
            session = AuthSession(
                user_id=user.id,
                access_token=access_token,
                refresh_token=refresh_token,
                expires_at=datetime.now() + self.access_token_expiry,
                created_at=datetime.now()
            )
            
            logger.info(f"✅ Login bem-sucedido: {email}")
            
            return {
                "success": True,
                "user": {
                    "id": user.id,
                    "email": user.email,
                    "username": user.username,
                    "full_name": user.full_name,
                    "is_premium": user.is_premium,
                    "subscription_tier": user.subscription_tier
                },
                "access_token": access_token,
                "refresh_token": refresh_token,
                "expires_at": session.expires_at.isoformat()
            }
            
        except Exception as e:
            logger.error(f"❌ Erro no login: {e}")
            return {"success": False, "error": "Erro interno no servidor"}
    
    def refresh_token(self, refresh_token: str) -> Dict:
        """Renova access token usando refresh token"""
        try:
            # Decodifica refresh token
            payload = jwt.decode(refresh_token, self.jwt_secret, algorithms=[self.jwt_algorithm])
            user_id = payload.get('user_id')
            
            if not user_id:
                return {"success": False, "error": "Token inválido"}
            
            # Verifica se usuário existe
            user = self._get_user_by_id(user_id)
            if not user or not user.is_active:
                return {"success": False, "error": "Usuário inválido"}
            
            # Gera novo access token
            new_access_token = self._generate_access_token(user_id)
            
            return {
                "success": True,
                "access_token": new_access_token,
                "expires_at": (datetime.now() + self.access_token_expiry).isoformat()
            }
            
        except jwt.ExpiredSignatureError:
            return {"success": False, "error": "Refresh token expirado"}
        except jwt.InvalidTokenError:
            return {"success": False, "error": "Token inválido"}
        except Exception as e:
            logger.error(f"❌ Erro ao renovar token: {e}")
            return {"success": False, "error": "Erro interno no servidor"}
    
    def logout_user(self, access_token: str) -> Dict:
        """Faz logout do usuário"""
        try:
            # Decodifica token
            payload = jwt.decode(access_token, self.jwt_secret, algorithms=[self.jwt_algorithm])
            user_id = payload.get('user_id')
            
            if user_id:
                # Em produção, invalidaria o token no Supabase
                logger.info(f"✅ Logout: {user_id}")
            
            return {"success": True, "message": "Logout realizado com sucesso"}
            
        except Exception as e:
            logger.error(f"❌ Erro no logout: {e}")
            return {"success": False, "error": "Erro interno no servidor"}
    
    def verify_token(self, access_token: str) -> Dict:
        """Verifica se access token é válido"""
        try:
            payload = jwt.decode(access_token, self.jwt_secret, algorithms=[self.jwt_algorithm])
            user_id = payload.get('user_id')
            
            if not user_id:
                return {"success": False, "error": "Token inválido"}
            
            # Busca usuário
            user = self._get_user_by_id(user_id)
            if not user or not user.is_active:
                return {"success": False, "error": "Usuário inválido"}
            
            return {
                "success": True,
                "user": {
                    "id": user.id,
                    "email": user.email,
                    "username": user.username,
                    "full_name": user.full_name,
                    "is_premium": user.is_premium,
                    "subscription_tier": user.subscription_tier
                }
            }
            
        except jwt.ExpiredSignatureError:
            return {"success": False, "error": "Token expirado"}
        except jwt.InvalidTokenError:
            return {"success": False, "error": "Token inválido"}
        except Exception as e:
            logger.error(f"❌ Erro ao verificar token: {e}")
            return {"success": False, "error": "Erro interno no servidor"}
    
    def update_user_profile(self, user_id: str, updates: Dict) -> Dict:
        """Atualiza perfil do usuário"""
        try:
            user = self._get_user_by_id(user_id)
            if not user:
                return {"success": False, "error": "Usuário não encontrado"}
            
            # Validações
            if 'email' in updates and not self._validate_email(updates['email']):
                return {"success": False, "error": "Email inválido"}
            
            if 'username' in updates and not self._validate_username(updates['username']):
                return {"success": False, "error": "Username inválido"}
            
            # Atualiza campos permitidos
            allowed_fields = ['username', 'full_name', 'avatar_url', 'preferences']
            for field in allowed_fields:
                if field in updates:
                    setattr(user, field, updates[field])
            
            # Salva no banco
            self._update_user_in_db(user)
            
            logger.info(f"✅ Perfil atualizado: {user_id}")
            
            return {
                "success": True,
                "message": "Perfil atualizado com sucesso",
                "user": {
                    "id": user.id,
                    "email": user.email,
                    "username": user.username,
                    "full_name": user.full_name,
                    "avatar_url": user.avatar_url,
                    "preferences": user.preferences
                }
            }
            
        except Exception as e:
            logger.error(f"❌ Erro ao atualizar perfil: {e}")
            return {"success": False, "error": "Erro interno no servidor"}
    
    def change_password(self, user_id: str, current_password: str, new_password: str) -> Dict:
        """Altera senha do usuário"""
        try:
            user = self._get_user_by_id(user_id)
            if not user:
                return {"success": False, "error": "Usuário não encontrado"}
            
            # Verifica senha atual
            if not self._verify_password(current_password, user.password_hash):
                return {"success": False, "error": "Senha atual incorreta"}
            
            # Valida nova senha
            if not self._validate_password(new_password):
                return {"success": False, "error": "Nova senha deve ter pelo menos 8 caracteres"}
            
            # Hash da nova senha
            new_password_hash = self._hash_password(new_password)
            
            # Atualiza senha
            user.password_hash = new_password_hash
            self._update_user_in_db(user)
            
            logger.info(f"✅ Senha alterada: {user_id}")
            
            return {"success": True, "message": "Senha alterada com sucesso"}
            
        except Exception as e:
            logger.error(f"❌ Erro ao alterar senha: {e}")
            return {"success": False, "error": "Erro interno no servidor"}
    
    def upgrade_subscription(self, user_id: str, tier: str) -> Dict:
        """Atualiza tier de assinatura"""
        try:
            user = self._get_user_by_id(user_id)
            if not user:
                return {"success": False, "error": "Usuário não encontrado"}
            
            # Valida tier
            valid_tiers = ['free', 'basic', 'premium', 'pro']
            if tier not in valid_tiers:
                return {"success": False, "error": "Tier inválido"}
            
            # Atualiza assinatura
            user.subscription_tier = tier
            user.is_premium = tier in ['premium', 'pro']
            
            # Salva no banco
            self._update_user_in_db(user)
            
            logger.info(f"✅ Assinatura atualizada: {user_id} -> {tier}")
            
            return {
                "success": True,
                "message": f"Assinatura atualizada para {tier}",
                "subscription_tier": tier,
                "is_premium": user.is_premium
            }
            
        except Exception as e:
            logger.error(f"❌ Erro ao atualizar assinatura: {e}")
            return {"success": False, "error": "Erro interno no servidor"}
    
    def generate_api_key(self, user_id: str, key_name: str) -> Dict:
        """Gera nova API key para usuário"""
        try:
            user = self._get_user_by_id(user_id)
            if not user:
                return {"success": False, "error": "Usuário não encontrado"}
            
            # Verifica limite de API keys
            if len(user.api_keys) >= 5:
                return {"success": False, "error": "Limite de API keys atingido (máximo 5)"}
            
            # Gera API key
            api_key = self._generate_api_key()
            key_data = {
                "name": key_name,
                "key": api_key,
                "created_at": datetime.now().isoformat(),
                "last_used": None
            }
            
            # Adiciona à lista
            user.api_keys.append(key_data)
            self._update_user_in_db(user)
            
            logger.info(f"✅ API key gerada: {user_id} - {key_name}")
            
            return {
                "success": True,
                "api_key": api_key,
                "key_name": key_name,
                "message": "API key gerada com sucesso"
            }
            
        except Exception as e:
            logger.error(f"❌ Erro ao gerar API key: {e}")
            return {"success": False, "error": "Erro interno no servidor"}
    
    def revoke_api_key(self, user_id: str, key_name: str) -> Dict:
        """Revoga API key do usuário"""
        try:
            user = self._get_user_by_id(user_id)
            if not user:
                return {"success": False, "error": "Usuário não encontrado"}
            
            # Remove API key
            user.api_keys = [k for k in user.api_keys if k['name'] != key_name]
            self._update_user_in_db(user)
            
            logger.info(f"✅ API key revogada: {user_id} - {key_name}")
            
            return {"success": True, "message": "API key revogada com sucesso"}
            
        except Exception as e:
            logger.error(f"❌ Erro ao revogar API key: {e}")
            return {"success": False, "error": "Erro interno no servidor"}
    
    # Métodos auxiliares privados
    
    def _validate_email(self, email: str) -> bool:
        """Valida formato de email"""
        import re
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    def _validate_password(self, password: str) -> bool:
        """Valida senha"""
        return len(password) >= 8
    
    def _validate_username(self, username: str) -> bool:
        """Valida username"""
        import re
        pattern = r'^[a-zA-Z0-9_]{3,20}$'
        return re.match(pattern, username) is not None
    
    def _hash_password(self, password: str) -> str:
        """Gera hash da senha"""
        salt = secrets.token_hex(16)
        hash_obj = hashlib.pbkdf2_hmac('sha256', password.encode(), salt.encode(), 100000)
        return f"{salt}:{hash_obj.hex()}"
    
    def _verify_password(self, password: str, password_hash: str) -> bool:
        """Verifica senha"""
        try:
            salt, hash_hex = password_hash.split(':')
            hash_obj = hashlib.pbkdf2_hmac('sha256', password.encode(), salt.encode(), 100000)
            return hash_obj.hex() == hash_hex
        except:
            return False
    
    def _generate_user_id(self) -> str:
        """Gera ID único para usuário"""
        return secrets.token_urlsafe(16)
    
    def _generate_access_token(self, user_id: str) -> str:
        """Gera access token JWT"""
        payload = {
            'user_id': user_id,
            'exp': datetime.utcnow() + self.access_token_expiry,
            'iat': datetime.utcnow()
        }
        return jwt.encode(payload, self.jwt_secret, algorithm=self.jwt_algorithm)
    
    def _generate_refresh_token(self, user_id: str) -> str:
        """Gera refresh token JWT"""
        payload = {
            'user_id': user_id,
            'exp': datetime.utcnow() + self.refresh_token_expiry,
            'iat': datetime.utcnow()
        }
        return jwt.encode(payload, self.jwt_secret, algorithm=self.jwt_algorithm)
    
    def _generate_api_key(self) -> str:
        """Gera API key única"""
        return f"sk_{secrets.token_urlsafe(32)}"
    
    def _user_exists(self, email: str) -> bool:
        """Verifica se usuário existe"""
        # Em produção, consultaria Supabase
        return email in [u.email for u in self.user_cache.values()]
    
    def _get_user_by_email(self, email: str) -> Optional[User]:
        """Busca usuário por email"""
        # Em produção, consultaria Supabase
        for user in self.user_cache.values():
            if user.email == email:
                return user
        return None
    
    def _get_user_by_id(self, user_id: str) -> Optional[User]:
        """Busca usuário por ID"""
        # Em produção, consultaria Supabase
        return self.user_cache.get(user_id)
    
    def _create_user_in_db(self, user_data: Dict):
        """Cria usuário no banco (simulado)"""
        user = User(
            id=user_data['id'],
            email=user_data['email'],
            username=user_data.get('username'),
            full_name=user_data.get('full_name'),
            avatar_url=None,
            is_premium=user_data['is_premium'],
            subscription_tier=user_data['subscription_tier'],
            created_at=datetime.fromisoformat(user_data['created_at']),
            last_login=datetime.now(),
            preferences=user_data.get('preferences', {}),
            api_keys=user_data.get('api_keys', []),
            is_active=user_data['is_active'],
            email_verified=user_data['email_verified']
        )
        user.password_hash = user_data['password_hash']
        self.user_cache[user.id] = user
    
    def _update_user_in_db(self, user: User):
        """Atualiza usuário no banco (simulado)"""
        self.user_cache[user.id] = user
    
    def _update_last_login(self, user_id: str):
        """Atualiza último login"""
        user = self._get_user_by_id(user_id)
        if user:
            user.last_login = datetime.now()
            self._update_user_in_db(user)
    
    def _send_verification_email(self, email: str):
        """Envia email de verificação (simulado)"""
        logger.info(f"📧 Email de verificação enviado para: {email}")
    
    def _is_rate_limited(self, email: str) -> bool:
        """Verifica se email está rate limited"""
        if email not in self.login_attempts:
            return False
        
        attempts, last_attempt = self.login_attempts[email]
        if attempts >= self.max_login_attempts:
            if datetime.now() - last_attempt < self.lockout_duration:
                return True
            else:
                # Reset após lockout
                del self.login_attempts[email]
        
        return False
    
    def _increment_login_attempts(self, email: str):
        """Incrementa tentativas de login"""
        if email not in self.login_attempts:
            self.login_attempts[email] = (1, datetime.now())
        else:
            attempts, _ = self.login_attempts[email]
            self.login_attempts[email] = (attempts + 1, datetime.now())
    
    def _reset_login_attempts(self, email: str):
        """Reset tentativas de login"""
        if email in self.login_attempts:
            del self.login_attempts[email]

# Função de teste
def test_supabase_auth():
    """Testa o sistema de autenticação"""
    print("🧪 Testando Sistema de Autenticação...")
    
    auth = SupabaseAuth()
    
    # Teste de registro
    print("\n📝 Teste de Registro:")
    result = auth.register_user(
        email="teste@sophitrend.com",
        password="senha123",
        username="teste_user",
        full_name="Usuário Teste"
    )
    print(f"  Resultado: {result}")
    
    # Teste de login
    print("\n🔑 Teste de Login:")
    result = auth.login_user("teste@sophitrend.com", "senha123")
    print(f"  Resultado: {result}")
    
    if result['success']:
        access_token = result['access_token']
        
        # Teste de verificação de token
        print("\n✅ Teste de Verificação de Token:")
        result = auth.verify_token(access_token)
        print(f"  Resultado: {result}")
        
        # Teste de atualização de perfil
        print("\n👤 Teste de Atualização de Perfil:")
        result = auth.update_user_profile(
            result['user']['id'],
            {"username": "novo_username", "full_name": "Novo Nome"}
        )
        print(f"  Resultado: {result}")
        
        # Teste de geração de API key
        print("\n🔑 Teste de Geração de API Key:")
        result = auth.generate_api_key(result['user']['id'], "Minha API Key")
        print(f"  Resultado: {result}")
    
    print("\n🎉 Teste de autenticação concluído!")

if __name__ == "__main__":
    test_supabase_auth()
