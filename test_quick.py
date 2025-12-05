#!/usr/bin/env python3
"""
Quick Test Script for AI-Enhanced Ubuntu Server Management System
Runs without external dependencies - tests core functionality
"""

import sys
import json
from datetime import datetime

# Add src to path
sys.path.insert(0, 'src')

def test_header(name):
    """Print test header"""
    print(f"\n{'='*60}")
    print(f"✓ Testing: {name}")
    print(f"{'='*60}")

def test_main_system():
    """Test 1: Core system initialization"""
    test_header("Core System Initialization")
    
    try:
        from main import AIServerManager
        manager = AIServerManager()
        
        assert manager.running == False, "System should start stopped"
        assert manager.system_state['status'] == 'initialized', "Status should be initialized"
        print("✓ AIServerManager created successfully")
        print(f"  - Status: {manager.system_state['status']}")
        print(f"  - Health Score: {manager.system_state['health_score']}")
        return True
    except Exception as e:
        print(f"✗ Failed: {e}")
        return False

def test_start_stop():
    """Test 2: System start/stop"""
    test_header("System Start/Stop Operations")
    
    try:
        from main import AIServerManager
        manager = AIServerManager()
        
        # Start system
        manager.start()
        assert manager.running == True, "System should be running"
        print("✓ System started successfully")
        print(f"  - Status: {manager.system_state['status']}")
        
        # Stop system
        manager.stop()
        assert manager.running == False, "System should be stopped"
        print("✓ System stopped successfully")
        print(f"  - Status: {manager.system_state['status']}")
        return True
    except Exception as e:
        print(f"✗ Failed: {e}")
        return False

def test_anomaly_detector():
    """Test 3: Anomaly Detection Model"""
    test_header("Anomaly Detector Model")
    
    try:
        from ai_models import AnomalyDetector
        import numpy as np
        
        detector = AnomalyDetector()
        print("✓ AnomalyDetector created")
        
        # Generate training data
        training_data = np.random.randn(100, 5)
        result = detector.train(training_data)
        
        assert result == True, "Training should succeed"
        assert detector.is_trained == True, "Model should be marked as trained"
        print(f"✓ Model trained on {detector.training_data_size} samples")
        
        # Test prediction on normal data
        normal_data = np.random.randn(5)
        prediction = detector.predict(normal_data)
        
        assert 'anomaly' in prediction, "Prediction should have anomaly field"
        assert 'score' in prediction, "Prediction should have score field"
        print(f"✓ Prediction made: anomaly={prediction['anomaly']}, score={prediction['score']:.2f}")
        
        # Test on anomalous data (far from mean)
        anomalous_data = np.ones(5) * 10
        anomaly_pred = detector.predict(anomalous_data)
        print(f"✓ Anomaly test: score={anomaly_pred['score']:.2f}")
        
        return True
    except Exception as e:
        print(f"✗ Failed: {e}")
        return False

def test_compliance_engine():
    """Test 4: Compliance Engine"""
    test_header("Compliance Engine")
    
    try:
        from compliance import ComplianceEngine
        
        engine = ComplianceEngine()
        print(f"✓ ComplianceEngine created with {len(engine.standards)} standards")
        
        # Test compliance check
        system_data = {
            'compliance': {
                'firewall_status': {'enabled': False},
                'security_patches': {'critical_updates': 0},
                'user_access': {'admin_users': 1}
            }
        }
        
        report = engine.check_all_compliance(system_data)
        
        assert 'overall_status' in report, "Report should have overall_status"
        assert 'total_violations' in report, "Report should have violation count"
        print(f"✓ Compliance check completed")
        print(f"  - Overall Status: {report['overall_status']}")
        print(f"  - Total Violations: {report['total_violations']}")
        print(f"  - Standards Checked: {', '.join(report['standards'].keys())}")
        
        return True
    except Exception as e:
        print(f"✗ Failed: {e}")
        return False

def test_notification_manager():
    """Test 5: Notification Manager"""
    test_header("Notification Manager")
    
    try:
        from communication import NotificationManager, AlertLevel, NotificationChannel
        
        manager = NotificationManager()
        print("✓ NotificationManager created")
        
        # Send test alert
        alert = manager.send_alert(
            level=AlertLevel.CRITICAL,
            title="Test Critical Alert",
            message="This is a test alert",
            source="test_script"
        )
        
        assert alert.id.startswith('ALT-'), "Alert should have proper ID"
        print(f"✓ Alert sent: {alert.id}")
        print(f"  - Level: {alert.level.value}")
        print(f"  - Title: {alert.title}")
        
        # Acknowledge alert
        ack_result = manager.acknowledge_alert(alert.id, "test_user")
        assert ack_result == True, "Alert should be acknowledged"
        print(f"✓ Alert acknowledged by test_user")
        
        # Get statistics
        stats = manager.get_notification_statistics()
        print(f"✓ Notification Statistics:")
        print(f"  - Total Alerts: {stats['total_alerts']}")
        print(f"  - Unacknowledged: {stats['unacknowledged_alerts']}")
        
        return True
    except Exception as e:
        print(f"✗ Failed: {e}")
        return False

def test_rest_api():
    """Test 6: REST API"""
    test_header("REST API Endpoints")
    
    try:
        from api import RestAPI
        
        api = RestAPI()
        print(f"✓ RestAPI created with {len(api.endpoints)} endpoints")
        
        # Test system status endpoint
        response = api.route_request("GET", "/api/system/status")
        assert 'status' in response, "Status endpoint should return status"
        print(f"✓ GET /api/system/status: {response['status']}")
        
        # Test metrics endpoint
        response = api.route_request("GET", "/api/metrics/performance")
        assert 'cpu_usage' in response, "Metrics should include CPU"
        print(f"✓ GET /api/metrics/performance: CPU={response['cpu_usage']}%")
        
        # Test compliance endpoint
        response = api.route_request("GET", "/api/compliance/status")
        assert 'overall_status' in response, "Compliance endpoint should return status"
        print(f"✓ GET /api/compliance/status: {response['overall_status']}")
        
        # Test alerts endpoint
        response = api.route_request("GET", "/api/alerts")
        assert 'active_alerts' in response, "Alerts endpoint should return count"
        print(f"✓ GET /api/alerts: {response['active_alerts']} active")
        
        # Test configuration endpoint
        config_data = {'monitoring': {'interval': 300}}
        response = api.route_request("POST", "/api/admin/configuration", config_data)
        assert response['status'] == 'updated', "Config should be updated"
        print(f"✓ POST /api/admin/configuration: Configuration updated")
        
        # List all endpoints
        endpoints = api.get_available_endpoints()
        print(f"\n✓ Available endpoints:")
        for ep in endpoints:
            print(f"  - {ep['method']:6} {ep['path']}")
        
        return True
    except Exception as e:
        print(f"✗ Failed: {e}")
        return False

def test_data_collection():
    """Test 7: Data Collection"""
    test_header("Data Collection Managers")
    
    try:
        from data_collection import (
            SystemMetricsCollector,
            LogCollector,
            ComplianceDataCollector,
            ExternalDataCollector,
            DataCollectionManager
        )
        
        manager = DataCollectionManager()
        print(f"✓ DataCollectionManager created with {len(manager.collectors)} collectors")
        
        # Start collection
        manager.start_all()
        print("✓ All collectors started")
        
        # Collect data
        data = manager.collect_all()
        assert 'sources' in data, "Collection should return sources"
        print(f"✓ Data collected from {len(data['sources'])} sources")
        
        for source, result in data['sources'].items():
            if 'error' not in result:
                print(f"  ✓ {source}: OK")
            else:
                print(f"  ! {source}: {result['error']}")
        
        # Stop collection
        manager.stop_all()
        print("✓ All collectors stopped")
        
        return True
    except Exception as e:
        print(f"✗ Failed: {e}")
        return False

def test_configuration():
    """Test 8: Configuration Management"""
    test_header("Configuration System")
    
    try:
        from main import AIServerManager
        
        manager = AIServerManager("config/settings.config")
        
        assert manager.config is not None, "Config should be loaded"
        assert 'system' in manager.config, "Config should have system section"
        print("✓ Configuration loaded successfully")
        print(f"  - System: {manager.config.get('system', {}).get('name')}")
        print(f"  - Version: {manager.config.get('system', {}).get('version')}")
        print(f"  - AI Models: {len(manager.config.get('ai_models', {}))}")
        print(f"  - Compliance Standards: {len(manager.config.get('compliance', {}).get('standards', {}))}")
        
        return True
    except Exception as e:
        print(f"✗ Failed: {e}")
        return False

def test_system_status():
    """Test 9: System Status Reporting"""
    test_header("System Status & Reporting")
    
    try:
        from main import AIServerManager
        
        manager = AIServerManager()
        manager.start()
        
        # Get status
        status = manager.get_system_status()
        print("✓ System Status:")
        print(f"  - Status: {status['status']}")
        print(f"  - Health: {status['health_score']}/100")
        print(f"  - Alerts: {status['active_alerts']}")
        print(f"  - Compliance: {status['compliance_status']}")
        
        # Add test alert
        alert = manager.add_alert("high", "Test Alert", "test")
        print(f"✓ Alert added: {alert['id']}")
        
        # Generate report
        report = manager.generate_report()
        print(f"✓ Report generated:")
        print(f"  - Sections: {len(report)}")
        print(f"  - Timestamp: {report['timestamp']}")
        
        manager.stop()
        return True
    except Exception as e:
        print(f"✗ Failed: {e}")
        return False

def run_all_tests():
    """Run all tests and report results"""
    print("\n" + "="*60)
    print("AI-ENHANCED UBUNTU SERVER MANAGEMENT SYSTEM")
    print("Test Suite - Quick Validation")
    print("="*60)
    
    tests = [
        ("Core System", test_main_system),
        ("Start/Stop", test_start_stop),
        ("Anomaly Detector", test_anomaly_detector),
        ("Compliance Engine", test_compliance_engine),
        ("Notifications", test_notification_manager),
        ("REST API", test_rest_api),
        ("Data Collection", test_data_collection),
        ("Configuration", test_configuration),
        ("System Status", test_system_status),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"\n✗ Test crashed: {e}")
            results.append((name, False))
    
    # Print summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status:8} | {name}")
    
    print("="*60)
    print(f"Results: {passed}/{total} tests passed ({int(passed/total*100)}%)")
    print("="*60)
    
    if passed == total:
        print("\n✓ ALL TESTS PASSED - System is operational!")
        return 0
    else:
        print(f"\n✗ {total-passed} test(s) failed - Review above for details")
        return 1

if __name__ == "__main__":
    sys.exit(run_all_tests())
