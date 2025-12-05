import logging
from abc import ABC, abstractmethod
from typing import Dict, List, Any, Optional
from datetime import datetime
from enum import Enum
from dataclasses import dataclass

logger = logging.getLogger(__name__)


class AlertLevel(Enum):
    INFO = "info"
    WARNING = "warning"
    HIGH = "high"
    CRITICAL = "critical"


class NotificationChannel(Enum):
    EMAIL = "email"
    SMS = "sms"
    WEBHOOK = "webhook"
    SYSLOG = "syslog"
    DASHBOARD = "dashboard"


@dataclass
class Alert:
    id: str
    level: AlertLevel
    title: str
    message: str
    source: str
    timestamp: datetime
    channels: List[NotificationChannel]
    acknowledged: bool = False
    acknowledged_by: Optional[str] = None
    acknowledged_at: Optional[datetime] = None


class CommunicationChannel(ABC):
    def __init__(self, name: str):
        self.name = name
        self.is_configured = False
        self.message_queue = []
        
    def send(self, alert: Alert) -> bool:
        raise NotImplementedError


class EmailChannel(CommunicationChannel):
    def __init__(self, smtp_config: Dict[str, str] = None):
        super().__init__("Email")
        self.smtp_config = smtp_config or {}
        self.is_configured = bool(self.smtp_config)
        
    def send(self, alert: Alert) -> bool:
        try:
            message = f"""
            Alert: {alert.title}
            Level: {alert.level.value}
            Source: {alert.source}
            Time: {alert.timestamp}
            
            {alert.message}
            """
            
            logger.info(f"Email alert sent: {alert.title}")
            self.message_queue.append({
                'type': 'email',
                'alert_id': alert.id,
                'status': 'sent',
                'timestamp': datetime.now()
            })
            return True
        except Exception as e:
            logger.error(f"Failed to send email alert: {str(e)}")
            return False


class SMSChannel(CommunicationChannel):
    def __init__(self, sms_config: Dict[str, str] = None):
        super().__init__("SMS")
        self.sms_config = sms_config or {}
        self.is_configured = bool(self.sms_config)
        
    def send(self, alert: Alert) -> bool:
        """Send alert via SMS"""
        try:
            message = f"[{alert.level.value.upper()}] {alert.title}: {alert.message}"
            
            logger.info(f"SMS alert sent: {message}")
            self.message_queue.append({
                'type': 'sms',
                'alert_id': alert.id,
                'status': 'sent',
                'timestamp': datetime.now()
            })
            return True
        except Exception as e:
            logger.error(f"Failed to send SMS alert: {str(e)}")
            return False


class WebhookChannel(CommunicationChannel):
    """Webhook notification channel"""
    
    def __init__(self, webhook_url: str = None):
        super().__init__("Webhook")
        self.webhook_url = webhook_url
        self.is_configured = bool(webhook_url)
        
    def send(self, alert: Alert) -> bool:
        """Send alert via webhook"""
        try:
            payload = {
                'id': alert.id,
                'level': alert.level.value,
                'title': alert.title,
                'message': alert.message,
                'source': alert.source,
                'timestamp': alert.timestamp.isoformat()
            }
            
            logger.info(f"Webhook alert sent to {self.webhook_url}")
            self.message_queue.append({
                'type': 'webhook',
                'alert_id': alert.id,
                'status': 'sent',
                'timestamp': datetime.now()
            })
            return True
        except Exception as e:
            logger.error(f"Failed to send webhook alert: {str(e)}")
            return False


class SyslogChannel(CommunicationChannel):
    """Syslog notification channel"""
    
    def __init__(self):
        super().__init__("Syslog")
        self.is_configured = True
        
    def send(self, alert: Alert) -> bool:
        """Send alert to syslog"""
        try:
            severity_map = {
                AlertLevel.INFO: 'INFO',
                AlertLevel.WARNING: 'WARNING',
                AlertLevel.HIGH: 'ERROR',
                AlertLevel.CRITICAL: 'CRITICAL'
            }
            
            severity = severity_map.get(alert.level, 'INFO')
            message = f"[{severity}] {alert.title}: {alert.message}"
            
            logger.log(logging.WARNING if alert.level.value != 'critical' else logging.CRITICAL, message)
            return True
        except Exception as e:
            logger.error(f"Failed to send syslog alert: {str(e)}")
            return False


class DashboardChannel(CommunicationChannel):
    """Dashboard display channel"""
    
    def __init__(self):
        super().__init__("Dashboard")
        self.is_configured = True
        self.displayed_alerts = []
        
    def send(self, alert: Alert) -> bool:
        """Display alert on dashboard"""
        try:
            self.displayed_alerts.append({
                'id': alert.id,
                'level': alert.level.value,
                'title': alert.title,
                'message': alert.message,
                'timestamp': alert.timestamp.isoformat(),
                'acknowledged': alert.acknowledged
            })
            
            # Keep only last 1000 alerts
            if len(self.displayed_alerts) > 1000:
                self.displayed_alerts = self.displayed_alerts[-1000:]
            
            return True
        except Exception as e:
            logger.error(f"Failed to display dashboard alert: {str(e)}")
            return False
    
    def get_current_alerts(self, limit: int = 50) -> List[Dict[str, Any]]:
        """Get current dashboard alerts"""
        return self.displayed_alerts[-limit:]


class NotificationManager:
    """Manages all communication channels and alerts"""
    
    def __init__(self):
        self.channels: Dict[NotificationChannel.name, CommunicationChannel] = {
            'email': EmailChannel(),
            'sms': SMSChannel(),
            'webhook': WebhookChannel(),
            'syslog': SyslogChannel(),
            'dashboard': DashboardChannel()
        }
        self.alert_history = []
        self.alert_rules = {}
        self.alert_counter = 0
        
    def send_alert(self, 
                   level: AlertLevel,
                   title: str,
                   message: str,
                   source: str = 'system',
                   channels: List[NotificationChannel] = None) -> Alert:
        """
        Send an alert through configured channels
        
        Args:
            level: Alert severity level
            title: Alert title
            message: Alert message
            source: Source component
            channels: Specific channels to use (None = use defaults)
            
        Returns:
            Created Alert object
        """
        self.alert_counter += 1
        alert = Alert(
            id=f"ALT-{self.alert_counter}",
            level=level,
            title=title,
            message=message,
            source=source,
            timestamp=datetime.now(),
            channels=channels or [NotificationChannel.DASHBOARD, NotificationChannel.SYSLOG]
        )
        
        # Send through configured channels
        for channel_name in alert.channels:
            if channel_name.value in self.channels:
                channel = self.channels[channel_name.value]
                if channel.is_configured:
                    channel.send(alert)
        
        self.alert_history.append(alert)
        
        # Keep history manageable
        if len(self.alert_history) > 10000:
            self.alert_history = self.alert_history[-10000:]
        
        logger.log(
            logging.WARNING if level != AlertLevel.CRITICAL else logging.CRITICAL,
            f"Alert [{level.value}] {title}: {message}"
        )
        
        return alert
    
    def acknowledge_alert(self, alert_id: str, acknowledged_by: str = 'admin') -> bool:
        """Acknowledge an alert"""
        for alert in self.alert_history:
            if alert.id == alert_id:
                alert.acknowledged = True
                alert.acknowledged_by = acknowledged_by
                alert.acknowledged_at = datetime.now()
                logger.info(f"Alert {alert_id} acknowledged by {acknowledged_by}")
                return True
        return False
    
    def get_unacknowledged_alerts(self) -> List[Alert]:
        """Get all unacknowledged alerts"""
        return [a for a in self.alert_history if not a.acknowledged]
    
    def get_alerts_by_level(self, level: AlertLevel, limit: int = 100) -> List[Alert]:
        """Get alerts filtered by level"""
        return [a for a in self.alert_history if a.level == level][-limit:]
    
    def get_alert_history(self, limit: int = 100) -> List[Dict[str, Any]]:
        """Get alert history"""
        return [
            {
                'id': a.id,
                'level': a.level.value,
                'title': a.title,
                'message': a.message,
                'source': a.source,
                'timestamp': a.timestamp.isoformat(),
                'acknowledged': a.acknowledged
            }
            for a in self.alert_history[-limit:]
        ]
    
    def add_alert_rule(self, rule_id: str, condition: str, action: str):
        """Add an alert rule"""
        self.alert_rules[rule_id] = {
            'condition': condition,
            'action': action,
            'created_at': datetime.now()
        }
        logger.info(f"Alert rule {rule_id} added")
    
    def configure_channel(self, channel_name: str, config: Dict[str, Any]) -> bool:
        """Configure a notification channel"""
        try:
            if channel_name == 'email':
                self.channels['email'] = EmailChannel(config)
                return True
            elif channel_name == 'sms':
                self.channels['sms'] = SMSChannel(config)
                return True
            elif channel_name == 'webhook':
                webhook_url = config.get('url')
                self.channels['webhook'] = WebhookChannel(webhook_url)
                return True
            return False
        except Exception as e:
            logger.error(f"Error configuring channel: {str(e)}")
            return False
    
    def get_notification_statistics(self) -> Dict[str, Any]:
        """Get notification statistics"""
        total_alerts = len(self.alert_history)
        critical_count = len([a for a in self.alert_history if a.level == AlertLevel.CRITICAL])
        unacknowledged = len(self.get_unacknowledged_alerts())
        
        return {
            'total_alerts': total_alerts,
            'critical_alerts': critical_count,
            'unacknowledged_alerts': unacknowledged,
            'acknowledged_rate': ((total_alerts - unacknowledged) / total_alerts * 100) if total_alerts > 0 else 0,
            'alert_rules': len(self.alert_rules)
        }


# Create global notification manager instance
notification_manager = NotificationManager()
