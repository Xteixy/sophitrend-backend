# 🚀 SOPHITREND - Sistema de Notificações em Tempo Real
# WebSockets, notificações push, alertas de trading

import asyncio
import json
import logging
from typing import Dict, List, Optional, Set, Callable
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta
from enum import Enum
import uuid
import websockets
from websockets.server import WebSocketServerProtocol
import threading
import time

logger = logging.getLogger(__name__)

class NotificationType(Enum):
    TRADE_SIGNAL = "trade_signal"
    PRICE_ALERT = "price_alert"
    NEWS_UPDATE = "news_update"
    SYSTEM_ALERT = "system_alert"
    PERFORMANCE_UPDATE = "performance_update"
    SUBSCRIPTION_EXPIRY = "subscription_expiry"

class NotificationPriority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"

@dataclass
class Notification:
    id: str
    user_id: str
    type: NotificationType
    priority: NotificationPriority
    title: str
    message: str
    data: Dict
    timestamp: datetime
    read: bool = False
    delivered: bool = False
    expires_at: Optional[datetime] = None

@dataclass
class PriceAlert:
    id: str
    user_id: str
    symbol: str
    target_price: float
    condition: str  # 'above', 'below', 'crosses'
    current_price: float
    triggered: bool = False
    created_at: datetime = None
    triggered_at: Optional[datetime] = None

class RealtimeNotificationSystem:
    def __init__(self, host: str = 'localhost', port: int = 8765):
        self.host = host
        self.port = port
        
        # WebSocket connections
        self.connections: Dict[str, WebSocketServerProtocol] = {}
        self.user_connections: Dict[str, Set[str]] = {}  # user_id -> connection_ids
        
        # Notificações
        self.notifications: Dict[str, Notification] = {}
        self.user_notifications: Dict[str, List[str]] = {}  # user_id -> notification_ids
        
        # Alertas de preço
        self.price_alerts: Dict[str, PriceAlert] = {}
        self.user_price_alerts: Dict[str, List[str]] = {}  # user_id -> alert_ids
        
        # Callbacks para eventos
        self.event_callbacks: Dict[str, List[Callable]] = {
            'notification_sent': [],
            'notification_read': [],
            'price_alert_triggered': [],
            'user_connected': [],
            'user_disconnected': []
        }
        
        # Configurações
        self.max_notifications_per_user = 100
        self.notification_retention_days = 30
        self.cleanup_interval = 3600  # 1 hora
        
        # Thread de limpeza
        self.cleanup_thread = None
        self.running = False
        
        logger.info("🔔 Sistema de notificações em tempo real inicializado")
    
    async def start(self):
        """Inicia o servidor WebSocket"""
        try:
            self.running = True
            
            # Inicia thread de limpeza
            self.cleanup_thread = threading.Thread(target=self._cleanup_worker, daemon=True)
            self.cleanup_thread.start()
            
            # Inicia servidor WebSocket
            async with websockets.serve(self._handle_connection, self.host, self.port):
                logger.info(f"🚀 Servidor de notificações rodando em ws://{self.host}:{self.port}")
                
                # Loop principal
                while self.running:
                    await asyncio.sleep(1)
                    
        except Exception as e:
            logger.error(f"❌ Erro ao iniciar servidor: {e}")
            self.running = False
    
    async def stop(self):
        """Para o servidor"""
        self.running = False
        
        # Fecha todas as conexões
        for conn_id in list(self.connections.keys()):
            await self._close_connection(conn_id)
        
        logger.info("🛑 Servidor de notificações parado")
    
    async def _handle_connection(self, websocket: WebSocketServerProtocol, path: str):
        """Gerencia nova conexão WebSocket"""
        connection_id = str(uuid.uuid4())
        
        try:
            # Aguarda autenticação
            auth_message = await websocket.recv()
            auth_data = json.loads(auth_message)
            
            if not self._authenticate_connection(auth_data):
                await websocket.send(json.dumps({
                    "type": "auth_error",
                    "message": "Autenticação falhou"
                }))
                return
            
            user_id = auth_data['user_id']
            
            # Registra conexão
            self.connections[connection_id] = websocket
            if user_id not in self.user_connections:
                self.user_connections[user_id] = set()
            self.user_connections[user_id].add(connection_id)
            
            # Envia notificações não lidas
            await self._send_unread_notifications(user_id, websocket)
            
            # Envia confirmação de conexão
            await websocket.send(json.dumps({
                "type": "connected",
                "message": "Conectado com sucesso",
                "user_id": user_id
            }))
            
            logger.info(f"🔗 Usuário conectado: {user_id} (conn: {connection_id})")
            
            # Notifica callbacks
            await self._notify_callbacks('user_connected', user_id)
            
            # Loop de mensagens
            async for message in websocket:
                await self._handle_message(connection_id, user_id, message)
                
        except websockets.exceptions.ConnectionClosed:
            logger.info(f"🔌 Conexão fechada: {connection_id}")
        except Exception as e:
            logger.error(f"❌ Erro na conexão {connection_id}: {e}")
        finally:
            await self._close_connection(connection_id)
    
    async def _handle_message(self, connection_id: str, user_id: str, message: str):
        """Processa mensagem recebida"""
        try:
            data = json.loads(message)
            msg_type = data.get('type')
            
            if msg_type == 'mark_read':
                notification_id = data.get('notification_id')
                await self.mark_notification_read(user_id, notification_id)
                
            elif msg_type == 'mark_all_read':
                await self.mark_all_notifications_read(user_id)
                
            elif msg_type == 'get_notifications':
                limit = data.get('limit', 50)
                await self._send_notifications(user_id, connection_id, limit)
                
            elif msg_type == 'create_price_alert':
                symbol = data.get('symbol')
                target_price = data.get('target_price')
                condition = data.get('condition')
                await self.create_price_alert(user_id, symbol, target_price, condition)
                
            elif msg_type == 'delete_price_alert':
                alert_id = data.get('alert_id')
                await self.delete_price_alert(user_id, alert_id)
                
            elif msg_type == 'ping':
                await self.connections[connection_id].send(json.dumps({"type": "pong"}))
                
        except Exception as e:
            logger.error(f"❌ Erro ao processar mensagem: {e}")
            await self.connections[connection_id].send(json.dumps({
                "type": "error",
                "message": "Erro ao processar mensagem"
            }))
    
    async def _close_connection(self, connection_id: str):
        """Fecha conexão WebSocket"""
        if connection_id in self.connections:
            websocket = self.connections[connection_id]
            
            # Remove de todas as listas de usuários
            for user_id, connections in self.user_connections.items():
                if connection_id in connections:
                    connections.remove(connection_id)
                    if not connections:
                        del self.user_connections[user_id]
                    break
            
            # Remove conexão
            del self.connections[connection_id]
            
            # Fecha WebSocket
            try:
                await websocket.close()
            except:
                pass
            
            logger.info(f"🔌 Conexão fechada: {connection_id}")
    
    def _authenticate_connection(self, auth_data: Dict) -> bool:
        """Autentica conexão WebSocket"""
        # Em produção, validaria JWT token
        user_id = auth_data.get('user_id')
        token = auth_data.get('token')
        
        if not user_id or not token:
            return False
        
        # Simula validação de token
        return len(token) > 10  # Validação básica
    
    # Métodos de notificação
    
    async def send_notification(self, 
                               user_id: str, 
                               notification_type: NotificationType,
                               priority: NotificationPriority,
                               title: str,
                               message: str,
                               data: Dict = None,
                               expires_in_hours: int = 24) -> str:
        """Envia notificação para usuário"""
        try:
            # Cria notificação
            notification_id = str(uuid.uuid4())
            expires_at = datetime.now() + timedelta(hours=expires_in_hours) if expires_in_hours > 0 else None
            
            notification = Notification(
                id=notification_id,
                user_id=user_id,
                type=notification_type,
                priority=priority,
                title=title,
                message=message,
                data=data or {},
                timestamp=datetime.now(),
                expires_at=expires_at
            )
            
            # Salva notificação
            self.notifications[notification_id] = notification
            
            if user_id not in self.user_notifications:
                self.user_notifications[user_id] = []
            self.user_notifications[user_id].append(notification_id)
            
            # Limita número de notificações por usuário
            if len(self.user_notifications[user_id]) > self.max_notifications_per_user:
                old_notification_id = self.user_notifications[user_id].pop(0)
                if old_notification_id in self.notifications:
                    del self.notifications[old_notification_id]
            
            # Envia em tempo real se usuário estiver online
            await self._send_notification_realtime(user_id, notification)
            
            logger.info(f"📨 Notificação enviada: {user_id} - {title}")
            
            # Notifica callbacks
            await self._notify_callbacks('notification_sent', notification)
            
            return notification_id
            
        except Exception as e:
            logger.error(f"❌ Erro ao enviar notificação: {e}")
            return None
    
    async def send_trade_signal(self, user_id: str, symbol: str, signal_type: str, confidence: float, price: float):
        """Envia notificação de sinal de trading"""
        title = f"Sinal de Trading: {symbol}"
        message = f"Novo sinal {signal_type} para {symbol} com confiança {confidence:.1f}% a {price:.5f}"
        
        data = {
            "symbol": symbol,
            "signal_type": signal_type,
            "confidence": confidence,
            "price": price,
            "timestamp": datetime.now().isoformat()
        }
        
        priority = NotificationPriority.HIGH if confidence > 80 else NotificationPriority.MEDIUM
        
        await self.send_notification(
            user_id=user_id,
            notification_type=NotificationType.TRADE_SIGNAL,
            priority=priority,
            title=title,
            message=message,
            data=data,
            expires_in_hours=48
        )
    
    async def send_price_alert(self, user_id: str, symbol: str, current_price: float, target_price: float, condition: str):
        """Envia alerta de preço"""
        title = f"Alerta de Preço: {symbol}"
        
        if condition == 'above':
            message = f"{symbol} atingiu {current_price:.5f} (acima de {target_price:.5f})"
        elif condition == 'below':
            message = f"{symbol} atingiu {current_price:.5f} (abaixo de {target_price:.5f})"
        else:
            message = f"{symbol} cruzou {target_price:.5f} (atual: {current_price:.5f})"
        
        data = {
            "symbol": symbol,
            "current_price": current_price,
            "target_price": target_price,
            "condition": condition,
            "timestamp": datetime.now().isoformat()
        }
        
        await self.send_notification(
            user_id=user_id,
            notification_type=NotificationType.PRICE_ALERT,
            priority=NotificationPriority.HIGH,
            title=title,
            message=message,
            data=data,
            expires_in_hours=24
        )
    
    async def send_news_update(self, user_id: str, headline: str, summary: str, impact: str):
        """Envia atualização de notícias"""
        title = f"Notícia: {headline[:50]}..."
        message = f"{summary[:100]}... Impacto: {impact}"
        
        data = {
            "headline": headline,
            "summary": summary,
            "impact": impact,
            "timestamp": datetime.now().isoformat()
        }
        
        priority = NotificationPriority.MEDIUM if impact == 'high' else NotificationPriority.LOW
        
        await self.send_notification(
            user_id=user_id,
            notification_type=NotificationType.NEWS_UPDATE,
            priority=priority,
            title=title,
            message=message,
            data=data,
            expires_in_hours=12
        )
    
    async def send_system_alert(self, user_id: str, title: str, message: str, priority: NotificationPriority = NotificationPriority.MEDIUM):
        """Envia alerta do sistema"""
        await self.send_notification(
            user_id=user_id,
            notification_type=NotificationType.SYSTEM_ALERT,
            priority=priority,
            title=title,
            message=message,
            expires_in_hours=72
        )
    
    # Métodos de gerenciamento
    
    async def mark_notification_read(self, user_id: str, notification_id: str):
        """Marca notificação como lida"""
        if notification_id in self.notifications:
            notification = self.notifications[notification_id]
            if notification.user_id == user_id:
                notification.read = True
                
                # Notifica callbacks
                await self._notify_callbacks('notification_read', notification)
                
                logger.info(f"✅ Notificação marcada como lida: {notification_id}")
    
    async def mark_all_notifications_read(self, user_id: str):
        """Marca todas as notificações do usuário como lidas"""
        if user_id in self.user_notifications:
            for notification_id in self.user_notifications[user_id]:
                if notification_id in self.notifications:
                    self.notifications[notification_id].read = True
            
            logger.info(f"✅ Todas as notificações marcadas como lidas: {user_id}")
    
    def get_user_notifications(self, user_id: str, limit: int = 50, unread_only: bool = False) -> List[Notification]:
        """Retorna notificações do usuário"""
        if user_id not in self.user_notifications:
            return []
        
        notifications = []
        for notification_id in reversed(self.user_notifications[user_id][-limit:]):
            if notification_id in self.notifications:
                notification = self.notifications[notification_id]
                if not unread_only or not notification.read:
                    notifications.append(notification)
        
        return notifications
    
    def get_unread_count(self, user_id: str) -> int:
        """Retorna número de notificações não lidas"""
        if user_id not in self.user_notifications:
            return 0
        
        count = 0
        for notification_id in self.user_notifications[user_id]:
            if notification_id in self.notifications:
                if not self.notifications[notification_id].read:
                    count += 1
        
        return count
    
    # Métodos de alertas de preço
    
    async def create_price_alert(self, user_id: str, symbol: str, target_price: float, condition: str):
        """Cria alerta de preço"""
        try:
            alert_id = str(uuid.uuid4())
            
            alert = PriceAlert(
                id=alert_id,
                user_id=user_id,
                symbol=symbol,
                target_price=target_price,
                condition=condition,
                current_price=0.0,  # Será atualizado
                created_at=datetime.now()
            )
            
            # Salva alerta
            self.price_alerts[alert_id] = alert
            
            if user_id not in self.user_price_alerts:
                self.user_price_alerts[user_id] = []
            self.user_price_alerts[user_id].append(alert_id)
            
            logger.info(f"🔔 Alerta de preço criado: {user_id} - {symbol} {condition} {target_price}")
            
            # Confirma criação
            await self._send_to_user(user_id, {
                "type": "price_alert_created",
                "alert_id": alert_id,
                "message": f"Alerta criado para {symbol}"
            })
            
        except Exception as e:
            logger.error(f"❌ Erro ao criar alerta de preço: {e}")
    
    async def delete_price_alert(self, user_id: str, alert_id: str):
        """Remove alerta de preço"""
        if alert_id in self.price_alerts:
            alert = self.price_alerts[alert_id]
            if alert.user_id == user_id:
                # Remove de todas as listas
                del self.price_alerts[alert_id]
                
                if user_id in self.user_price_alerts:
                    self.user_price_alerts[user_id] = [aid for aid in self.user_price_alerts[user_id] if aid != alert_id]
                
                logger.info(f"🗑️ Alerta de preço removido: {alert_id}")
                
                # Confirma remoção
                await self._send_to_user(user_id, {
                    "type": "price_alert_deleted",
                    "alert_id": alert_id,
                    "message": "Alerta removido com sucesso"
                })
    
    async def check_price_alerts(self, symbol: str, current_price: float):
        """Verifica e dispara alertas de preço"""
        alerts_to_trigger = []
        
        for alert_id, alert in self.price_alerts.items():
            if alert.symbol == symbol and not alert.triggered:
                triggered = False
                
                if alert.condition == 'above' and current_price >= alert.target_price:
                    triggered = True
                elif alert.condition == 'below' and current_price <= alert.target_price:
                    triggered = True
                elif alert.condition == 'crosses':
                    # Verifica se cruzou o preço alvo
                    if (alert.current_price < alert.target_price and current_price >= alert.target_price) or \
                       (alert.current_price > alert.target_price and current_price <= alert.target_price):
                        triggered = True
                
                if triggered:
                    alert.triggered = True
                    alert.triggered_at = datetime.now()
                    alerts_to_trigger.append(alert)
        
        # Dispara alertas
        for alert in alerts_to_trigger:
            await self.send_price_alert(
                alert.user_id,
                alert.symbol,
                current_price,
                alert.target_price,
                alert.condition
            )
            
            # Notifica callbacks
            await self._notify_callbacks('price_alert_triggered', alert)
            
            logger.info(f"🔔 Alerta de preço disparado: {alert.user_id} - {alert.symbol}")
    
    # Métodos auxiliares
    
    async def _send_notification_realtime(self, user_id: str, notification: Notification):
        """Envia notificação em tempo real"""
        message = {
            "type": "notification",
            "notification": asdict(notification)
        }
        
        await self._send_to_user(user_id, message)
    
    async def _send_notifications(self, user_id: str, connection_id: str, limit: int):
        """Envia lista de notificações"""
        notifications = self.get_user_notifications(user_id, limit)
        
        message = {
            "type": "notifications_list",
            "notifications": [asdict(n) for n in notifications],
            "unread_count": self.get_unread_count(user_id)
        }
        
        if connection_id in self.connections:
            await self.connections[connection_id].send(json.dumps(message))
    
    async def _send_unread_notifications(self, user_id: str, websocket: WebSocketServerProtocol):
        """Envia notificações não lidas"""
        unread_notifications = self.get_user_notifications(user_id, unread_only=True)
        
        if unread_notifications:
            message = {
                "type": "unread_notifications",
                "notifications": [asdict(n) for n in unread_notifications],
                "count": len(unread_notifications)
            }
            
            await websocket.send(json.dumps(message))
    
    async def _send_to_user(self, user_id: str, message: Dict):
        """Envia mensagem para usuário específico"""
        if user_id in self.user_connections:
            message_json = json.dumps(message)
            
            for connection_id in self.user_connections[user_id]:
                if connection_id in self.connections:
                    try:
                        await self.connections[connection_id].send(message_json)
                    except Exception as e:
                        logger.error(f"❌ Erro ao enviar mensagem: {e}")
                        # Remove conexão problemática
                        await self._close_connection(connection_id)
    
    async def _notify_callbacks(self, event: str, data):
        """Notifica callbacks registrados"""
        if event in self.event_callbacks:
            for callback in self.event_callbacks[event]:
                try:
                    if asyncio.iscoroutinefunction(callback):
                        await callback(data)
                    else:
                        callback(data)
                except Exception as e:
                    logger.error(f"❌ Erro no callback {event}: {e}")
    
    def register_callback(self, event: str, callback: Callable):
        """Registra callback para evento"""
        if event in self.event_callbacks:
            self.event_callbacks[event].append(callback)
        else:
            self.event_callbacks[event] = [callback]
    
    def _cleanup_worker(self):
        """Worker para limpeza periódica"""
        while self.running:
            try:
                # Remove notificações expiradas
                current_time = datetime.now()
                expired_notifications = []
                
                for notification_id, notification in self.notifications.items():
                    if notification.expires_at and current_time > notification.expires_at:
                        expired_notifications.append(notification_id)
                
                for notification_id in expired_notifications:
                    del self.notifications[notification_id]
                
                # Remove notificações antigas
                cutoff_date = current_time - timedelta(days=self.notification_retention_days)
                old_notifications = []
                
                for notification_id, notification in self.notifications.items():
                    if notification.timestamp < cutoff_date:
                        old_notifications.append(notification_id)
                
                for notification_id in old_notifications:
                    del self.notifications[notification_id]
                
                if expired_notifications or old_notifications:
                    logger.info(f"🧹 Limpeza: {len(expired_notifications)} expiradas, {len(old_notifications)} antigas removidas")
                
                time.sleep(self.cleanup_interval)
                
            except Exception as e:
                logger.error(f"❌ Erro na limpeza: {e}")
                time.sleep(60)  # Espera 1 minuto em caso de erro

# Função de teste
async def test_notification_system():
    """Testa o sistema de notificações"""
    print("🧪 Testando Sistema de Notificações...")
    
    # Inicializa sistema
    notification_system = RealtimeNotificationSystem(port=8766)
    
    # Registra callbacks
    def on_notification_sent(notification):
        print(f"📨 Callback: Notificação enviada para {notification.user_id}")
    
    def on_price_alert_triggered(alert):
        print(f"🔔 Callback: Alerta de preço disparado para {alert.user_id}")
    
    notification_system.register_callback('notification_sent', on_notification_sent)
    notification_system.register_callback('price_alert_triggered', on_price_alert_triggered)
    
    # Testa envio de notificações
    print("\n📨 Testando envio de notificações...")
    
    # Notificação de trading
    await notification_system.send_trade_signal(
        user_id="user123",
        symbol="EUR/USD",
        signal_type="BUY",
        confidence=85.5,
        price=1.1050
    )
    
    # Notificação de notícias
    await notification_system.send_news_update(
        user_id="user123",
        headline="Fed anuncia mudança na política monetária",
        summary="Federal Reserve anunciou hoje uma mudança significativa na política de juros",
        impact="high"
    )
    
    # Alerta do sistema
    await notification_system.send_system_alert(
        user_id="user123",
        title="Manutenção Programada",
        message="Sistema estará em manutenção das 2h às 4h UTC",
        priority=NotificationPriority.MEDIUM
    )
    
    # Testa alertas de preço
    print("\n🔔 Testando alertas de preço...")
    
    await notification_system.create_price_alert(
        user_id="user123",
        symbol="EUR/USD",
        target_price=1.1100,
        condition="above"
    )
    
    # Simula verificação de preços
    await notification_system.check_price_alerts("EUR/USD", 1.1150)
    
    # Mostra estatísticas
    print("\n📊 Estatísticas:")
    print(f"  Total de notificações: {len(notification_system.notifications)}")
    print(f"  Notificações do usuário: {len(notification_system.get_user_notifications('user123'))}")
    print(f"  Não lidas: {notification_system.get_unread_count('user123')}")
    print(f"  Alertas de preço: {len(notification_system.price_alerts)}")
    
    print("\n🎉 Teste de notificações concluído!")

if __name__ == "__main__":
    asyncio.run(test_notification_system())
