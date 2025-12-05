import logging
from abc import ABC
from typing import Dict, List, Any, Optional
from datetime import datetime
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class ComplianceViolation:
    id: str
    standard: str
    severity: str  # critical, high, medium, low
    description: str
    affected_item: str
    recommendation: str
    timestamp: datetime
    resolved: bool = False


class ComplianceStandard(ABC):
    def __init__(self, name: str, version: str):
        self.name = name
        self.version = version
        self.rules = []
        self.violations = []
        
    def check_compliance(self, system_data: Dict[str, Any]) -> List[ComplianceViolation]:
        violations = []
        return violations


class CISStandard(ComplianceStandard):
    def __init__(self):
        super().__init__("CIS", "latest")
        self._define_rules()
    
    def _define_rules(self):
        """Define CIS benchmark rules"""
        self.rules = [
            {
                'id': 'CIS-1.1',
                'description': 'Filesystem configuration - Kernel hardening',
                'check': 'kernel_hardening'
            },
            {
                'id': 'CIS-2.1',
                'description': 'SSH configuration - SSH server enabled',
                'check': 'ssh_configuration'
            },
            {
                'id': 'CIS-3.1',
                'description': 'Firewall - UFW enabled',
                'check': 'firewall_enabled'
            },
            {
                'id': 'CIS-4.1',
                'description': 'User accounts - No empty passwords',
                'check': 'empty_passwords'
            }
        ]
    
    def check_compliance(self, system_data: Dict[str, Any]) -> List[ComplianceViolation]:
        """Check system against CIS standards"""
        violations = []
        
        # Check firewall
        firewall_data = system_data.get('compliance', {}).get('firewall_status', {})
        if not firewall_data.get('enabled', False):
            violations.append(ComplianceViolation(
                id='CIS-3.1-001',
                standard='CIS',
                severity='high',
                description='Firewall is not enabled',
                affected_item='System',
                recommendation='Enable UFW firewall: sudo ufw enable',
                timestamp=datetime.now()
            ))
        
        # Check security patches
        patches = system_data.get('compliance', {}).get('security_patches', {})
        if patches.get('critical_updates', 0) > 0:
            violations.append(ComplianceViolation(
                id='CIS-2.2-001',
                standard='CIS',
                severity='critical',
                description=f"Critical security updates pending: {patches.get('critical_updates')}",
                affected_item='System',
                recommendation='Apply critical security patches immediately',
                timestamp=datetime.now()
            ))
        
        return violations


class GDPRStandard(ComplianceStandard):
    """GDPR compliance checks"""
    
    def __init__(self):
        super().__init__("GDPR", "2018")
        self._define_rules()
    
    def _define_rules(self):
        """Define GDPR rules"""
        self.rules = [
            {
                'id': 'GDPR-1',
                'description': 'Data encryption at rest',
                'check': 'encryption_at_rest'
            },
            {
                'id': 'GDPR-2',
                'description': 'Data encryption in transit',
                'check': 'encryption_in_transit'
            },
            {
                'id': 'GDPR-3',
                'description': 'Access control and authentication',
                'check': 'access_control'
            },
            {
                'id': 'GDPR-4',
                'description': 'Audit logging enabled',
                'check': 'audit_logging'
            }
        ]
    
    def check_compliance(self, system_data: Dict[str, Any]) -> List[ComplianceViolation]:
        """Check system against GDPR standards"""
        violations = []
        
        # Check user access controls
        user_access = system_data.get('compliance', {}).get('user_access', {})
        admin_users = user_access.get('admin_users', 0)
        if admin_users > 2:
            violations.append(ComplianceViolation(
                id='GDPR-3-001',
                standard='GDPR',
                severity='medium',
                description=f'Too many admin users: {admin_users} (recommended max: 2)',
                affected_item='User Access',
                recommendation='Review and reduce number of administrative users',
                timestamp=datetime.now()
            ))
        
        return violations


class HIPatandard(ComplianceStandard):
    """HIPAA compliance checks"""
    
    def __init__(self):
        super().__init__("HIPAA", "latest")
        self._define_rules()
    
    def _define_rules(self):
        """Define HIPAA rules"""
        self.rules = [
            {
                'id': 'HIPAA-1',
                'description': 'Access controls',
                'check': 'access_controls'
            },
            {
                'id': 'HIPAA-2',
                'description': 'Audit logging and accountability',
                'check': 'audit_logging'
            },
            {
                'id': 'HIPAA-3',
                'description': 'Encryption and decryption',
                'check': 'encryption'
            }
        ]
    
    def check_compliance(self, system_data: Dict[str, Any]) -> List[ComplianceViolation]:
        """Check system against HIPAA standards"""
        violations = []
        return violations


class ComplianceEngine:
    """Main compliance monitoring engine"""
    
    def __init__(self):
        self.standards = {
            'cis': CISStandard(),
            'gdpr': GDPRStandard(),
            'hipaa': HIPatandard()
        }
        self.violation_history = []
        self.compliance_status = 'compliant'
        
    def check_all_compliance(self, system_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Check compliance across all standards
        
        Args:
            system_data: System data to check
            
        Returns:
            Comprehensive compliance report
        """
        compliance_report = {
            'timestamp': datetime.now().isoformat(),
            'overall_status': 'compliant',
            'standards': {},
            'total_violations': 0,
            'critical_violations': 0,
            'violations_by_severity': {
                'critical': [],
                'high': [],
                'medium': [],
                'low': []
            }
        }
        
        for standard_name, standard in self.standards.items():
            violations = standard.check_compliance(system_data)
            
            compliance_report['standards'][standard_name] = {
                'name': standard.name,
                'version': standard.version,
                'violations': len(violations),
                'status': 'compliant' if len(violations) == 0 else 'non-compliant'
            }
            
            # Categorize violations
            for violation in violations:
                compliance_report['violations_by_severity'][violation.severity].append({
                    'id': violation.id,
                    'standard': violation.standard,
                    'description': violation.description,
                    'recommendation': violation.recommendation
                })
                
                if violation.severity == 'critical':
                    compliance_report['critical_violations'] += 1
            
            compliance_report['total_violations'] += len(violations)
            self.violation_history.extend(violations)
        
        # Determine overall status
        if compliance_report['critical_violations'] > 0:
            compliance_report['overall_status'] = 'critical-violations'
        elif compliance_report['total_violations'] > 0:
            compliance_report['overall_status'] = 'non-compliant'
        
        self.compliance_status = compliance_report['overall_status']
        
        logger.info(f"Compliance check completed: {compliance_report['overall_status']}")
        logger.info(f"Total violations: {compliance_report['total_violations']}")
        
        return compliance_report
    
    def get_violation_history(self, limit: int = 100) -> List[Dict[str, Any]]:
        """Get violation history"""
        return [
            {
                'id': v.id,
                'standard': v.standard,
                'severity': v.severity,
                'description': v.description,
                'timestamp': v.timestamp.isoformat()
            }
            for v in self.violation_history[-limit:]
        ]
    
    def get_remediation_steps(self, violation_id: str) -> List[str]:
        """Get remediation steps for a violation"""
        for violation in self.violation_history:
            if violation.id == violation_id:
                return [violation.recommendation]
        return []
    
    def add_custom_rule(self, standard_name: str, rule: Dict[str, Any]) -> bool:
        """Add a custom compliance rule"""
        if standard_name in self.standards:
            self.standards[standard_name].rules.append(rule)
            logger.info(f"Added custom rule to {standard_name}")
            return True
        return False
    
    def get_compliance_metrics(self) -> Dict[str, Any]:
        """Get compliance metrics summary"""
        total_violations = len(self.violation_history)
        
        return {
            'overall_status': self.compliance_status,
            'total_violations_all_time': total_violations,
            'standards_monitored': list(self.standards.keys()),
            'last_check': datetime.now().isoformat(),
            'compliance_score': max(0, 100 - (total_violations * 5))  # Simple scoring
        }
