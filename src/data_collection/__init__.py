import logging
import os
import json
import subprocess
from abc import ABC, abstractmethod
from typing import Dict, List, Any, Optional
from datetime import datetime
from dataclasses import dataclass, asdict

logger = logging.getLogger(__name__)


@dataclass
class MetricSnapshot:
    timestamp: datetime
    cpu_usage: float
    memory_usage: float
    memory_available: float
    disk_usage: float
    network_bytes_sent: int
    network_bytes_recv: int
    active_processes: int
    load_average: Dict[str, float]


class BaseCollector(ABC):
    def __init__(self, name: str):
        self.name = name
        self.last_collection_time = None
        self.is_active = False
        
    @abstractmethod
    def collect(self) -> Dict[str, Any]:
        pass
    
    def start(self):
        self.is_active = True
        logger.info(f"{self.name} collector started")
    
    def stop(self):
        self.is_active = False
        logger.info(f"{self.name} collector stopped")


class SystemMetricsCollector(BaseCollector):
    def __init__(self):
        super().__init__("SystemMetrics")
        self.metrics_history = []
        
    def collect(self) -> Dict[str, Any]:
        try:
            metrics = {
                'timestamp': datetime.now().isoformat(),
                'cpu': self._collect_cpu_metrics(),
                'memory': self._collect_memory_metrics(),
                'disk': self._collect_disk_metrics(),
                'network': self._collect_network_metrics(),
                'processes': self._collect_process_info()
            }
            
            self.last_collection_time = datetime.now()
            self.metrics_history.append(metrics)
            
            # Keep only last 1000 readings
            if len(self.metrics_history) > 1000:
                self.metrics_history = self.metrics_history[-1000:]
            
            logger.debug("System metrics collected successfully")
            return metrics
            
        except Exception as e:
            logger.error(f"Error collecting system metrics: {str(e)}")
            return {'error': str(e)}
    
    def _collect_cpu_metrics(self) -> Dict[str, Any]:
        try:
            cpu_info = {
                'usage_percent': 0,  # Would be populated from /proc/stat in real implementation
                'cores': self._get_cpu_count(),
                'frequency': 0
            }
            return cpu_info
        except Exception as e:
            logger.warning(f"Error collecting CPU metrics: {str(e)}")
            return {}
    
    def _collect_memory_metrics(self) -> Dict[str, Any]:
        """Collect memory metrics"""
        try:
            memory_info = {
                'total': 0,
                'available': 0,
                'used': 0,
                'percent': 0,
                'swap_total': 0,
                'swap_used': 0
            }
            return memory_info
        except Exception as e:
            logger.warning(f"Error collecting memory metrics: {str(e)}")
            return {}
    
    def _collect_disk_metrics(self) -> Dict[str, Any]:
        """Collect disk metrics"""
        try:
            disk_info = {
                'root_total': 0,
                'root_used': 0,
                'root_free': 0,
                'root_percent': 0,
                'partitions': []
            }
            return disk_info
        except Exception as e:
            logger.warning(f"Error collecting disk metrics: {str(e)}")
            return {}
    
    def _collect_network_metrics(self) -> Dict[str, Any]:
        """Collect network metrics"""
        try:
            network_info = {
                'bytes_sent': 0,
                'bytes_recv': 0,
                'packets_sent': 0,
                'packets_recv': 0,
                'interfaces': []
            }
            return network_info
        except Exception as e:
            logger.warning(f"Error collecting network metrics: {str(e)}")
            return {}
    
    def _collect_process_info(self) -> Dict[str, Any]:
        """Collect process information"""
        try:
            return {
                'total_processes': 0,
                'running': 0,
                'sleeping': 0,
                'zombie': 0
            }
        except Exception as e:
            logger.warning(f"Error collecting process info: {str(e)}")
            return {}
    
    def _get_cpu_count(self) -> int:
        """Get number of CPU cores"""
        try:
            return len(os.sched_getaffinity(0))
        except:
            return 1
    
    def get_history(self, limit: int = 100) -> List[Dict[str, Any]]:
        """Get historical metrics"""
        return self.metrics_history[-limit:]


class LogCollector(BaseCollector):
    """Collects and parses Ubuntu Server logs"""
    
    def __init__(self, log_paths: Optional[List[str]] = None):
        super().__init__("LogCollector")
        self.log_paths = log_paths or [
            '/var/log/syslog',
            '/var/log/auth.log',
            '/var/log/kernel.log'
        ]
        self.last_positions = {}
        
    def collect(self) -> Dict[str, Any]:
        """
        Collect new log entries from system logs
        
        Returns:
            Dictionary containing recent log entries
        """
        logs = {
            'timestamp': datetime.now().isoformat(),
            'entries': [],
            'errors': [],
            'security_events': [],
            'system_events': []
        }
        
        for log_path in self.log_paths:
            try:
                if os.path.exists(log_path):
                    entries = self._read_log_file(log_path)
                    logs['entries'].extend(entries)
                else:
                    logger.warning(f"Log file not found: {log_path}")
            except Exception as e:
                logs['errors'].append(f"Error reading {log_path}: {str(e)}")
                logger.error(f"Error reading log {log_path}: {str(e)}")
        
        self.last_collection_time = datetime.now()
        return logs
    
    def _read_log_file(self, path: str, lines: int = 100) -> List[Dict[str, Any]]:
        """Read recent lines from a log file"""
        entries = []
        try:
            with open(path, 'r', errors='ignore') as f:
                # Get last N lines
                log_lines = f.readlines()[-lines:]
                
                for i, line in enumerate(log_lines):
                    entry = {
                        'line_number': i,
                        'content': line.strip(),
                        'timestamp': datetime.now().isoformat(),
                        'level': self._detect_log_level(line)
                    }
                    entries.append(entry)
        except Exception as e:
            logger.warning(f"Error reading {path}: {str(e)}")
        
        return entries
    
    def _detect_log_level(self, line: str) -> str:
        """Detect log level from line content"""
        line_lower = line.lower()
        
        if any(word in line_lower for word in ['critical', 'fatal', 'emergency']):
            return 'CRITICAL'
        elif any(word in line_lower for word in ['error', 'err']):
            return 'ERROR'
        elif any(word in line_lower for word in ['warning', 'warn']):
            return 'WARNING'
        elif any(word in line_lower for word in ['info']):
            return 'INFO'
        else:
            return 'DEBUG'


class ComplianceDataCollector(BaseCollector):
    """Collects compliance-related data"""
    
    def __init__(self):
        super().__init__("ComplianceData")
        self.compliance_checks = {}
        
    def collect(self) -> Dict[str, Any]:
        """
        Collect compliance-related data
        
        Returns:
            Dictionary containing compliance information
        """
        compliance_data = {
            'timestamp': datetime.now().isoformat(),
            'security_patches': self._check_security_patches(),
            'firewall_status': self._check_firewall(),
            'user_access': self._check_user_access(),
            'password_policies': self._check_password_policies(),
            'file_permissions': self._check_file_permissions()
        }
        
        self.last_collection_time = datetime.now()
        return compliance_data
    
    def _check_security_patches(self) -> Dict[str, Any]:
        """Check security patch status"""
        return {
            'total_patches': 0,
            'security_updates_available': 0,
            'critical_updates': 0,
            'last_check': datetime.now().isoformat()
        }
    
    def _check_firewall(self) -> Dict[str, Any]:
        """Check firewall status"""
        return {
            'enabled': False,
            'active_rules': 0,
            'ports_open': []
        }
    
    def _check_user_access(self) -> Dict[str, Any]:
        """Check user access controls"""
        return {
            'total_users': 0,
            'admin_users': 0,
            'disabled_users': 0,
            'last_login_analysis': {}
        }
    
    def _check_password_policies(self) -> Dict[str, Any]:
        """Check password policy compliance"""
        return {
            'policy_enforced': False,
            'min_length': 0,
            'expiration_days': 0,
            'history_count': 0
        }
    
    def _check_file_permissions(self) -> Dict[str, Any]:
        """Check file permission compliance"""
        return {
            'critical_files_checked': 0,
            'permission_violations': 0,
            'recommendations': []
        }


class ExternalDataCollector(BaseCollector):
    """Collects data from external sources"""
    
    def __init__(self):
        super().__init__("ExternalData")
        self.external_sources = [
            'https://ubuntu.com/security/notices',  # Security bulletins
            'https://cve.mitre.org',  # CVE database
        ]
        
    def collect(self) -> Dict[str, Any]:
        """
        Collect data from external sources
        
        Returns:
            Dictionary containing external data
        """
        external_data = {
            'timestamp': datetime.now().isoformat(),
            'security_bulletins': self._fetch_security_bulletins(),
            'threat_intelligence': self._fetch_threat_intel(),
            'compliance_standards': self._fetch_compliance_standards()
        }
        
        return external_data
    
    def _fetch_security_bulletins(self) -> List[Dict[str, Any]]:
        """Fetch latest security bulletins"""
        return []
    
    def _fetch_threat_intel(self) -> List[Dict[str, Any]]:
        """Fetch threat intelligence"""
        return []
    
    def _fetch_compliance_standards(self) -> List[Dict[str, Any]]:
        """Fetch compliance standards"""
        return [
            {'name': 'CIS', 'version': 'latest'},
            {'name': 'NIST', 'version': 'latest'},
            {'name': 'GDPR', 'version': '2018'},
            {'name': 'HIPAA', 'version': 'latest'}
        ]


class DataCollectionManager:
    """Manages all data collectors"""
    
    def __init__(self):
        self.collectors = {
            'metrics': SystemMetricsCollector(),
            'logs': LogCollector(),
            'compliance': ComplianceDataCollector(),
            'external': ExternalDataCollector()
        }
        self.collection_frequency = 300  # 5 minutes
        self.data_store = []
        
    def start_all(self):
        """Start all collectors"""
        for collector in self.collectors.values():
            collector.start()
        logger.info("All data collectors started")
    
    def stop_all(self):
        """Stop all collectors"""
        for collector in self.collectors.values():
            collector.stop()
        logger.info("All data collectors stopped")
    
    def collect_all(self) -> Dict[str, Any]:
        """Collect data from all sources"""
        collected_data = {
            'timestamp': datetime.now().isoformat(),
            'sources': {}
        }
        
        for name, collector in self.collectors.items():
            try:
                collected_data['sources'][name] = collector.collect()
            except Exception as e:
                logger.error(f"Error collecting from {name}: {str(e)}")
                collected_data['sources'][name] = {'error': str(e)}
        
        self.data_store.append(collected_data)
        
        # Keep only last 10000 collections
        if len(self.data_store) > 10000:
            self.data_store = self.data_store[-10000:]
        
        return collected_data
    
    def get_collected_data(self, source: str = None, limit: int = 100) -> List[Dict[str, Any]]:
        """Retrieve collected data"""
        if source:
            return [d['sources'].get(source) for d in self.data_store[-limit:] if source in d['sources']]
        return self.data_store[-limit:]
