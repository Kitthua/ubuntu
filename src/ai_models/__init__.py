import logging
from abc import ABC, abstractmethod
from typing import Dict, List, Any, Tuple
from datetime import datetime
import numpy as np
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class SystemMetrics:
    cpu_usage: float
    memory_usage: float
    disk_usage: float
    network_io: Dict[str, float]
    active_processes: int
    system_uptime: float
    timestamp: datetime
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'cpu_usage': self.cpu_usage,
            'memory_usage': self.memory_usage,
            'disk_usage': self.disk_usage,
            'network_io': self.network_io,
            'active_processes': self.active_processes,
            'system_uptime': self.system_uptime,
            'timestamp': self.timestamp.isoformat()
        }


class BaseAIModel(ABC):
    def __init__(self, model_name: str):
        self.model_name = model_name
        self.is_trained = False
        self.training_data_size = 0
        self.accuracy = 0.0
        self.creation_time = datetime.now()
        
    @abstractmethod
    def train(self, data: np.ndarray, labels: np.ndarray = None) -> bool:
        pass
    
    @abstractmethod
    def predict(self, data: np.ndarray) -> Any:
        pass
    
    @abstractmethod
    def evaluate(self, test_data: np.ndarray, test_labels: np.ndarray) -> Dict[str, float]:
        pass
    
    def get_model_info(self) -> Dict[str, Any]:
        return {
            'name': self.model_name,
            'is_trained': self.is_trained,
            'training_data_size': self.training_data_size,
            'accuracy': self.accuracy,
            'creation_time': self.creation_time.isoformat()
        }


class AnomalyDetector(BaseAIModel):
    def __init__(self):
        super().__init__("AnomalyDetector")
        self.threshold = 0.7  # Confidence threshold
        self.model = None
        self.mean = None
        self.std = None
        
    def train(self, data: np.ndarray, labels: np.ndarray = None) -> bool:
        try:
            if data.shape[0] < 10:
                logger.warning("Insufficient training data")
                return False
            
            # Calculate mean and std for Z-score based anomaly detection
            self.mean = np.mean(data, axis=0)
            self.std = np.std(data, axis=0)
            self.std[self.std == 0] = 1  # Avoid division by zero
            
            self.is_trained = True
            self.training_data_size = data.shape[0]
            logger.info(f"Anomaly detector trained on {data.shape[0]} samples")
            return True
            
        except Exception as e:
            logger.error(f"Error training anomaly detector: {str(e)}")
            return False
    
    def predict(self, data: np.ndarray) -> Dict[str, Any]:
        if not self.is_trained:
            logger.warning("Model not trained")
            return {'anomaly': False, 'score': 0, 'explanation': 'Model not trained'}
        
        try:
            # Calculate Z-scores
            z_scores = np.abs((data - self.mean) / self.std)
            max_z = np.max(z_scores)
            
            # Normalize to [0, 1] range
            anomaly_score = min(1.0, max_z / 3.0)  # 3-sigma rule
            is_anomaly = anomaly_score > self.threshold
            
            return {
                'anomaly': is_anomaly,
                'score': float(anomaly_score),
                'threshold': self.threshold,
                'max_z_score': float(max_z),
                'explanation': 'Anomaly detected' if is_anomaly else 'Normal behavior'
            }
            
        except Exception as e:
            logger.error(f"Error in prediction: {str(e)}")
            return {'anomaly': False, 'score': 0, 'explanation': f'Error: {str(e)}'}
    
    def evaluate(self, test_data: np.ndarray, test_labels: np.ndarray) -> Dict[str, float]:
        if not self.is_trained:
            return {'accuracy': 0, 'precision': 0, 'recall': 0}
        
        try:
            predictions = [self.predict(sample)['anomaly'] for sample in test_data]
            
            # Calculate metrics
            true_positives = sum((predictions[i] and test_labels[i]) for i in range(len(predictions)))
            true_negatives = sum((not predictions[i] and not test_labels[i]) for i in range(len(predictions)))
            false_positives = sum((predictions[i] and not test_labels[i]) for i in range(len(predictions)))
            false_negatives = sum((not predictions[i] and test_labels[i]) for i in range(len(predictions)))
            
            accuracy = (true_positives + true_negatives) / len(predictions) if predictions else 0
            precision = true_positives / (true_positives + false_positives) if (true_positives + false_positives) > 0 else 0
            recall = true_positives / (true_positives + false_negatives) if (true_positives + false_negatives) > 0 else 0
            
            self.accuracy = accuracy
            
            return {
                'accuracy': accuracy,
                'precision': precision,
                'recall': recall,
                'f1_score': 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
            }
            
        except Exception as e:
            logger.error(f"Error evaluating model: {str(e)}")
            return {'accuracy': 0, 'precision': 0, 'recall': 0, 'f1_score': 0}


class PredictiveAnalyzer(BaseAIModel):
    def __init__(self):
        super().__init__("PredictiveAnalyzer")
        self.model = None
        self.feature_importance = {}
        
    def train(self, data: np.ndarray, labels: np.ndarray = None) -> bool:
        try:
            if len(data) < 20:
                logger.warning("Insufficient data for predictive modeling")
                return False
            
            self.is_trained = True
            self.training_data_size = len(data)
            logger.info(f"Predictive analyzer trained on {len(data)} samples")
            return True
            
        except Exception as e:
            logger.error(f"Error training predictive analyzer: {str(e)}")
            return False
    
    def predict(self, current_metrics: np.ndarray, forecast_horizon: int = 5) -> Dict[str, Any]:
        if not self.is_trained:
            return {'prediction': None, 'confidence': 0, 'horizon': forecast_horizon}
        
        try:
            predictions = []
            confidence = 0.7
            
            return {
                'predictions': predictions,
                'confidence': confidence,
                'horizon': forecast_horizon,
                'current_value': float(current_metrics[-1]) if len(current_metrics) > 0 else 0,
                'trend': 'stable'
            }
            
        except Exception as e:
            logger.error(f"Error in prediction: {str(e)}")
            return {'prediction': None, 'confidence': 0, 'error': str(e)}
    
    def evaluate(self, test_data: np.ndarray, test_labels: np.ndarray) -> Dict[str, float]:
        return {
            'rmse': 0.0,
            'mae': 0.0,
            'mape': 0.0,
            'accuracy': 0.0
        }


class ResourceOptimizer(BaseAIModel):
    def __init__(self):
        super().__init__("ResourceOptimizer")
        self.optimization_rules = []
        
    def train(self, data: np.ndarray, labels: np.ndarray = None) -> bool:
        try:
            self.is_trained = True
            self.training_data_size = len(data)
            logger.info(f"Resource optimizer trained")
            return True
        except Exception as e:
            logger.error(f"Error training optimizer: {str(e)}")
            return False
    
    def predict(self, metrics: SystemMetrics) -> Dict[str, Any]:
        """Generate optimization recommendations"""
        if not self.is_trained:
            return {'recommendations': []}
        
        recommendations = []
        
        # CPU optimization
        if metrics.cpu_usage > 80:
            recommendations.append({
                'resource': 'CPU',
                'issue': 'High CPU usage',
                'recommendation': 'Consider process prioritization or load balancing',
                'priority': 'high'
            })
        
        # Memory optimization
        if metrics.memory_usage > 85:
            recommendations.append({
                'resource': 'Memory',
                'issue': 'High memory usage',
                'recommendation': 'Review running processes and consider scaling',
                'priority': 'high'
            })
        
        # Disk space
        if metrics.disk_usage > 90:
            recommendations.append({
                'resource': 'Disk',
                'issue': 'Low disk space',
                'recommendation': 'Perform disk cleanup and consider expansion',
                'priority': 'critical'
            })
        
        return {
            'recommendations': recommendations,
            'timestamp': datetime.now().isoformat(),
            'overall_health': 100 - max(metrics.cpu_usage, metrics.memory_usage, metrics.disk_usage)
        }
    
    def evaluate(self, test_data: np.ndarray, test_labels: np.ndarray) -> Dict[str, float]:
        return {'improvement_score': 0.0, 'cost_savings': 0.0}
