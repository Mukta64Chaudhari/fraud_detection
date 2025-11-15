# Production-Grade Fraud Detection System 
A complete, production-realistic AI-driven fraud detection system for financial institutions with 
proper ML pipelines, feature stores, security, and explainability. 
## Key Features -    
**Feature Store**: Redis-backed with SQLite fallback for consistent train/inference 
features -    -    -    -    -    -    -    -    
**Production ML**: Cross-validated models with calibration and versioning 
**Security**: API key authentication, rate limiting, input validation 
**Explainability**: SHAP for transactions, TF-IDF token analysis for text 
**Multi-Modal Fusion**: Configurable weighted or multiplicative fusion 
**Real-Time Scoring**: Sub-100ms inference with proper feature engineering 
**Audit Trail**: Complete logging of all decisions and analyst actions 
**Mobile-First UI**: Customer app with 360px mobile layout 
**Analyst Dashboard**: Priority queue, SHAP visualizations, case management 
## Architecture Overview 
``` 
┌─────────────┐     ┌──────────────┐     ┌─────────────┐ 
│  Customer   │────▶│   FastAPI    │────▶│  Analyst    │ 
│  UI (8501)  │     │   + Auth     │     │  UI (8502)  │ 
└─────────────┘     └──────────────┘     └─────────────┘ 
                           │ 
                           ├──────▶ Feature Store (Redis/SQLite) 
                           │ 
                           ├──────▶ Models (Versioned) 
                           │ 
                           └──────▶ SQLite Audit DB 
``` 
 
## Quick Start (Windows) 
 
### 1. Setup Environment 
 
```cmd 
python -m venv venv 
venv\Scripts\activate 
pip install -r requirements.txt 
``` 
 
### 2. Configure Environment 
 
Copy `.env.example` to `.env` and set: 
``` 
API_KEY=your-secret-key-here 
ADMIN_API_KEY=admin-secret-key 
FEATURE_STORE_TYPE=sqlite 
REDIS_URL=redis://localhost:6379/0 
``` 
### 3. Generate Data & Train Models 
```cmd 
python scripts\generate_synthetic.py 
python train\train_text_model.py 
python train\train_tx_model.py 
``` 
### 4. Start Services 
**Terminal 1 - API Server:** 
```cmd 
venv\Scripts\activate 
python -m uvicorn api.app:app --host 0.0.0.0 --port 8000 
``` 
**Terminal 2 - Customer UI:** 
```cmd 
venv\Scripts\activate 
streamlit run ui\customer_app.py --server.port 8501 
``` 
**Terminal 3 - Analyst UI:** 
```cmd 
venv\Scripts\activate 
streamlit run ui\analyst_app.py --server.port 8502 
``` 
### 5. Run Demo 
```cmd 
venv\Scripts\activate 
python demo\replay.py --stream kyc_scam_to_transfer --speed 2.0 
``` 
## Production Deployment 
For production deployment: 
1. **Use Redis** for feature store (set `FEATURE_STORE_TYPE=redis`) 
2. **Use PostgreSQL** instead of SQLite for audit storage 
3. **Enable HTTPS** with proper TLS certificates 
4. **Deploy behind load balancer** (Nginx/ALB) 
5. **Use secrets manager** for API keys (AWS Secrets Manager/Vault) 
6. **Enable monitoring** (Prometheus + Grafana) 
7. **Implement backup** and disaster recovery 
## Testing 
Run tests: 
```cmd 
pytest tests/ -v 
``` 
## API Documentation 
Once running, visit: - API Docs: http://localhost:8000/docs - Health Check: http://localhost:8000/health - Metrics: http://localhost:8000/metrics (requires API key) 