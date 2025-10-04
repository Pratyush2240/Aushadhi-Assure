from flask import Flask, request, jsonify
import pandas as pd
import numpy as np
import joblib
import json
import pickle
import os
from datetime import datetime
import logging
from werkzeug.exceptions import BadRequest

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# ========== Global Variables ==========
models = {}
encoders = {}
feature_columns = []
ayurveda_taste_mapping = {}
model_info = {}

# ========== Load Models and Metadata ==========
def load_models():
    global models, encoders, feature_columns, ayurveda_taste_mapping, model_info
    
    try:
        print("🔄 Loading Ayurveda taste classification models...")
        
        # Load CatBoost models
        models['taste'] = joblib.load('ayurveda_taste_classification.pkl')
        models['herb'] = joblib.load('ayurveda_herb_classification.pkl')
        models['quality'] = joblib.load('ayurveda_quality_assessment.pkl')
        
        # Load label encoders
        with open('ayurveda_label_encoders.pkl', 'rb') as f:
            encoders = pickle.load(f)
        
        # Try to load feature columns, but create fallback if file doesn't exist
        try:
            with open('ayurveda_feature_columns.json', 'r') as f:
                loaded_features = json.load(f)
                # Convert to strings to ensure hashability
                feature_columns = [str(feature) for feature in loaded_features]
        except FileNotFoundError:
            print("⚠️ Feature columns file not found, using default feature set")
            # Create default feature columns based on our feature engineering
            feature_columns = create_default_feature_columns()
        
        # Try to load other files with fallbacks
        try:
            with open('ayurveda_taste_mapping.json', 'r') as f:
                ayurveda_taste_mapping = json.load(f)
        except FileNotFoundError:
            ayurveda_taste_mapping = create_default_taste_mapping()
        
        try:
            with open('ayurveda_model_info.json', 'r') as f:
                model_info = json.load(f)
        except FileNotFoundError:
            model_info = create_default_model_info()
        
        print("✅ Models loaded successfully!")
        print(f"🌿 Herb classes: {encoders['herb'].classes_}")
        print(f"👅 Taste classes: {encoders['taste'].classes_}")
        print(f"⭐ Quality classes: {encoders['quality'].classes_}")
        print(f"🔢 Feature count: {len(feature_columns)}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error loading models: {str(e)}")
        logger.error(f"Model loading error: {str(e)}", exc_info=True)
        return False

def create_default_feature_columns():
    """Create default feature column names in the expected order"""
    return [
        'ph', 'tds', 'mq135', 'temperature', 'humidity',
        'sweet_indicator', 'alkaline_strength', 'sugar_proxy',
        'sour_indicator', 'acidity_strength', 'acid_concentration',
        'neutral_ph', 'salt_indicator', 'high_tds',
        'bitter_indicator', 'alkaloid_proxy', 'bitter_gas_ph',
        'temp_corrected_ph', 'humidity_corrected_tds', 'gas_temp_interaction',
        'ph_tds_ratio', 'gas_humidity_ratio', 'sensor_interaction',
        'high_ph', 'low_ph', 'high_gas', 'optimal_temp', 'optimal_humidity'
    ]

def create_default_taste_mapping():
    """Create default Ayurvedic taste mapping"""
    return {
        'sweet': 'Madhura',
        'sour': 'Amla', 
        'salty': 'Lavana',
        'bitter': 'Tikta',
        'pungent': 'Katu',
        'astringent': 'Kashaya'
    }

def create_default_model_info():
    """Create default model info"""
    return {
        'system_type': 'Ayurveda_Electronic_Tongue',
        'model_type': 'CatBoost',
        'sensors': ['pH', 'TDS', 'MQ135_Gas', 'DHT11_Temperature', 'DHT11_Humidity'],
        'target_tastes': ['sweet', 'sour', 'salty', 'bitter']
    }

def engineer_taste_features(ph, tds, mq135, temperature, humidity):
    """
    Engineer taste-specific features from ESP32 sensor readings
    Same feature engineering as used in training
    """
    features = {}
    
    # Ensure all inputs are float
    ph = float(ph)
    tds = float(tds)
    mq135 = float(mq135)
    temperature = float(temperature)
    humidity = float(humidity)
    
    # Original sensor readings
    features['ph'] = ph
    features['tds'] = tds
    features['mq135'] = mq135
    features['temperature'] = temperature
    features['humidity'] = humidity
    
    # === Sweet (Madhura) Features ===
    features['sweet_indicator'] = float((ph > 7.0)) * tds / 1000
    features['alkaline_strength'] = max(0.0, ph - 7.0)
    features['sugar_proxy'] = tds * features['alkaline_strength']
    
    # === Sour (Amla) Features ===
    features['sour_indicator'] = max(0.0, 7.0 - ph)
    features['acidity_strength'] = features['sour_indicator'] ** 1.5
    features['acid_concentration'] = features['acidity_strength'] * tds / 1000
    
    # === Salty (Lavana) Features ===
    features['neutral_ph'] = 1.0 - abs(ph - 7.0) / 7.0
    features['salt_indicator'] = tds * features['neutral_ph']
    features['high_tds'] = float(tds > 700)  # Ensure float, not int
    
    # === Bitter (Tikta) Features ===
    features['bitter_indicator'] = mq135 * float(ph > 6.5)
    features['alkaloid_proxy'] = mq135 / 100 * features['alkaline_strength']
    features['bitter_gas_ph'] = mq135 * ph / 100
    
    # === Environmental Correction Features ===
    features['temp_corrected_ph'] = ph * (1 + (temperature - 25) / 100)
    features['humidity_corrected_tds'] = tds * (1 + (humidity - 50) / 200)
    features['gas_temp_interaction'] = mq135 * temperature / 1000
    
    # === Ratio and Interaction Features ===
    features['ph_tds_ratio'] = ph / (tds + 1)
    features['gas_humidity_ratio'] = mq135 / (humidity + 1)
    features['sensor_interaction'] = ph * tds * mq135 / 100000
    
    # === Threshold-based Features ===
    features['high_ph'] = float(ph > 7.5)
    features['low_ph'] = float(ph < 6.5)
    features['high_tds'] = float(tds > 800)
    features['high_gas'] = float(mq135 > 150)
    features['optimal_temp'] = float(20 <= temperature <= 30)
    features['optimal_humidity'] = float(40 <= humidity <= 70)
    
    return features

def create_feature_vector(sensor_data):
    """
    Create feature vector from sensor data matching training features
    """
    try:
        # Engineer features
        engineered = engineer_taste_features(
            sensor_data['ph'],
            sensor_data['tds'], 
            sensor_data['mq135'],
            sensor_data['temperature'],
            sensor_data['humidity']
        )
        
        # Create feature vector in correct order
        feature_vector = []
        missing_features = []
        
        for feature_name in feature_columns:
            feature_name_str = str(feature_name)  # Ensure string
            if feature_name_str in engineered:
                value = engineered[feature_name_str]
                # Ensure value is a scalar float
                if isinstance(value, (list, np.ndarray)):
                    value = float(value[0]) if len(value) > 0 else 0.0
                else:
                    value = float(value)
                feature_vector.append(value)
            else:
                missing_features.append(feature_name_str)
                feature_vector.append(0.0)  # Default value
        
        if missing_features:
            logger.warning(f"Missing features: {missing_features[:5]}...")  # Log first 5
        
        # Convert to numpy array and ensure proper shape
        feature_array = np.array(feature_vector, dtype=np.float64)
        return feature_array.reshape(1, -1)
        
    except Exception as e:
        logger.error(f"Error creating feature vector: {str(e)}", exc_info=True)
        raise ValueError(f"Feature engineering failed: {str(e)}")

def get_confidence_level(probability):
    """Convert probability to confidence level"""
    if probability >= 0.8:
        return "High"
    elif probability >= 0.6:
        return "Medium"
    else:
        return "Low"

def validate_sensor_data(data):
    """Validate ESP32 sensor data"""
    required_fields = ['ph', 'tds', 'mq135', 'temperature', 'humidity']
    
    for field in required_fields:
        if field not in data:
            raise ValueError(f"Missing required field: {field}")
        
        value = data[field]
        if not isinstance(value, (int, float)) or np.isnan(value) or np.isinf(value):
            raise ValueError(f"Invalid data type or value for {field}: {value}")
    
    # Validate sensor ranges
    if not (0 <= data['ph'] <= 14):
        logger.warning(f"pH out of typical range: {data['ph']}")
        # Don't raise error, just log warning for now
    if not (0 <= data['tds'] <= 5000):
        logger.warning(f"TDS out of typical range: {data['tds']}")
    if not (0 <= data['mq135'] <= 1000):
        logger.warning(f"MQ135 out of typical range: {data['mq135']}")
    if not (-10 <= data['temperature'] <= 50):
        logger.warning(f"Temperature out of typical range: {data['temperature']}")
    if not (0 <= data['humidity'] <= 100):
        logger.warning(f"Humidity out of typical range: {data['humidity']}")

# ========== API Routes ==========
@app.route('/', methods=['GET'])
def home():
    return jsonify({
        'status': 'success',
        'message': '🌿 Ayurveda Electronic Tongue API',
        'system': 'ESP32 4-Sensor Taste Classification',
        'endpoints': {
            '/sensor_data': 'POST - Main prediction endpoint',
            '/health': 'GET - Health check',
            '/model_info': 'GET - Model information',
            '/taste_mapping': 'GET - Ayurvedic taste mapping'
        }
    })

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'models_loaded': len(models) == 3,
        'ready': True
    })

@app.route('/model_info', methods=['GET'])
def get_model_info():
    return jsonify({
        'status': 'success',
        'model_info': model_info,
        'ayurveda_tastes': ayurveda_taste_mapping
    })

@app.route('/taste_mapping', methods=['GET'])
def get_taste_mapping():
    return jsonify({
        'status': 'success',
        'ayurveda_tastes': ayurveda_taste_mapping,
        'target_tastes': model_info.get('target_tastes', []),
        'sensors': model_info.get('sensors', [])
    })

@app.route('/sensor_data', methods=['POST'])
def predict_from_sensors():
    """
    Main prediction endpoint for ESP32 sensor data
    """
    try:
        # Get JSON data from ESP32
        if not request.is_json:
            return jsonify({
                'status': 'error',
                'message': 'Content-Type must be application/json'
            }), 400
        
        data = request.get_json()
        logger.info(f"📡 Received sensor data: {data}")
        
        # Validate sensor data
        validate_sensor_data(data)
        
        # Create feature vector
        logger.info("Creating feature vector...")
        X = create_feature_vector(data)
        logger.info(f"Feature vector shape: {X.shape}")
        
        # Make predictions
        predictions = {}
        
        # === Taste Prediction (Primary) ===
        logger.info("Making taste prediction...")
        taste_pred = models['taste'].predict(X)[0]
        taste_proba = models['taste'].predict_proba(X)[0]
        taste_class = encoders['taste'].classes_[taste_pred]
        taste_confidence = float(taste_proba[taste_pred])
        
        predictions['dominant_taste'] = taste_class
        predictions['taste_confidence'] = taste_confidence
        predictions['taste_confidence_level'] = get_confidence_level(taste_confidence)
        predictions['ayurveda_taste'] = ayurveda_taste_mapping.get(taste_class, taste_class)
        
        # Top 3 taste predictions
        top_taste_indices = np.argsort(taste_proba)[::-1][:3]
        top_tastes = []
        for idx in top_taste_indices:
            taste_name = encoders['taste'].classes_[idx]
            probability = float(taste_proba[idx])
            top_tastes.append({
                'taste': taste_name,
                'ayurveda_name': ayurveda_taste_mapping.get(taste_name, taste_name),
                'probability': probability,
                'confidence_level': get_confidence_level(probability)
            })
        predictions['top_3_tastes'] = top_tastes
        
        # === Herb Prediction ===
        logger.info("Making herb prediction...")
        herb_pred = models['herb'].predict(X)[0]
        herb_proba = models['herb'].predict_proba(X)[0]
        herb_class = encoders['herb'].classes_[herb_pred]
        herb_confidence = float(herb_proba[herb_pred])
        
        predictions['herb_class'] = herb_class
        predictions['herb_confidence'] = herb_confidence
        predictions['herb_confidence_level'] = get_confidence_level(herb_confidence)
        
        # Top 3 herb predictions
        top_herb_indices = np.argsort(herb_proba)[::-1][:3]
        top_herbs = []
        for idx in top_herb_indices:
            herb_name = encoders['herb'].classes_[idx]
            probability = float(herb_proba[idx])
            top_herbs.append({
                'herb': herb_name,
                'probability': probability,
                'confidence_level': get_confidence_level(probability)
            })
        predictions['top_3_herbs'] = top_herbs
        
        # === Quality Prediction ===
        logger.info("Making quality prediction...")
        quality_pred = models['quality'].predict(X)[0]
        quality_proba = models['quality'].predict_proba(X)[0]
        quality_class = encoders['quality'].classes_[quality_pred]
        quality_confidence = float(quality_proba[quality_pred])
        
        predictions['quality'] = quality_class
        predictions['quality_confidence'] = quality_confidence
        predictions['quality_confidence_level'] = get_confidence_level(quality_confidence)
        
        # Quality score (0-1 scale where 1 is best quality)
        quality_scores = {'Premium': 1.0, 'Standard': 0.7, 'Below_Standard': 0.4}
        quality_score = quality_scores.get(quality_class, 0.5)
        predictions['quality_score'] = quality_score
        
        # === Sensor Analysis ===
        sensor_analysis = {
            'ph_status': 'Acidic' if data['ph'] < 6.5 else 'Neutral' if data['ph'] < 7.5 else 'Alkaline',
            'tds_level': 'Low' if data['tds'] < 300 else 'Medium' if data['tds'] < 800 else 'High',
            'gas_level': 'Low' if data['mq135'] < 100 else 'Medium' if data['mq135'] < 200 else 'High',
            'environmental': {
                'temperature_status': 'Optimal' if 20 <= data['temperature'] <= 30 else 'Suboptimal',
                'humidity_status': 'Optimal' if 40 <= data['humidity'] <= 70 else 'Suboptimal'
            }
        }
        
        # === Response ===
        response = {
            'status': 'success',
            'timestamp': datetime.now().isoformat(),
            'device_id': data.get('device_id', 'Unknown'),
            'sensor_readings': {
                'ph': float(data['ph']),
                'tds': float(data['tds']),
                'mq135': float(data['mq135']),
                'temperature': float(data['temperature']),
                'humidity': float(data['humidity'])
            },
            'sensor_analysis': sensor_analysis,
            'predictions': predictions,
            'model_info': {
                'type': 'CatBoost_Ayurveda_Electronic_Tongue',
                'version': '1.0',
                'target_tastes': model_info.get('target_tastes', [])
            }
        }
        
        logger.info(f"🎯 Predictions: Taste={taste_class}({taste_confidence:.3f}), Herb={herb_class}({herb_confidence:.3f}), Quality={quality_class}({quality_confidence:.3f})")
        
        return jsonify(response)
        
    except ValueError as e:
        logger.error(f"Validation error: {str(e)}")
        return jsonify({
            'status': 'error',
            'message': f'Validation error: {str(e)}',
            'timestamp': datetime.now().isoformat()
        }), 400
        
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}", exc_info=True)
        return jsonify({
            'status': 'error',
            'message': f'Prediction failed: {str(e)}',
            'timestamp': datetime.now().isoformat()
        }), 500

@app.route('/batch_predict', methods=['POST'])
def batch_predict():
    """
    Batch prediction endpoint for multiple sensor readings
    """
    try:
        data = request.get_json()
        
        if 'sensor_readings' not in data:
            return jsonify({
                'status': 'error',
                'message': 'Missing sensor_readings array'
            }), 400
        
        sensor_readings = data['sensor_readings']
        results = []
        
        for i, reading in enumerate(sensor_readings):
            try:
                validate_sensor_data(reading)
                X = create_feature_vector(reading)
                
                # Quick predictions (just dominant classes)
                taste_pred = models['taste'].predict(X)[0]
                herb_pred = models['herb'].predict(X)[0]
                quality_pred = models['quality'].predict(X)[0]
                
                results.append({
                    'reading_index': i,
                    'predictions': {
                        'taste': encoders['taste'].classes_[taste_pred],
                        'ayurveda_taste': ayurveda_taste_mapping.get(encoders['taste'].classes_[taste_pred], encoders['taste'].classes_[taste_pred]),
                        'herb': encoders['herb'].classes_[herb_pred],
                        'quality': encoders['quality'].classes_[quality_pred]
                    },
                    'sensor_data': reading
                })
                
            except Exception as e:
                results.append({
                    'reading_index': i,
                    'error': str(e),
                    'sensor_data': reading
                })
        
        return jsonify({
            'status': 'success',
            'timestamp': datetime.now().isoformat(),
            'batch_size': len(sensor_readings),
            'results': results
        })
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e),
            'timestamp': datetime.now().isoformat()
        }), 500

# ========== Error Handlers ==========
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'status': 'error',
        'message': 'Endpoint not found',
        'available_endpoints': ['/', '/sensor_data', '/health', '/model_info', '/taste_mapping']
    }), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'status': 'error',
        'message': 'Internal server error',
        'timestamp': datetime.now().isoformat()
    }), 500

# ========== Main Function ==========
if __name__ == '__main__':
    print("🌿 Starting Ayurveda Electronic Tongue Flask API...")
    
    # Load models
    if not load_models():
        print("❌ Failed to load models. Exiting...")
        exit(1)
    
    print("🚀 API Server Ready!")
    print("📡 ESP32 can now send data to: http://192.168.1.16:5000/sensor_data")
    print("🌿 Ayurvedic taste classification system active")
    
    # Run Flask app
    app.run(
        host='0.0.0.0',  # Accept connections from any IP
        port=5000,
        debug=True,      # Enable debug mode for development
        threaded=True    # Enable threading for concurrent requests
    )