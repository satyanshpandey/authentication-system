from fastapi import FastAPI
app = FastAPI(title="Authentication System")


@app.get("/")
def home():
    return {
        "message": "Authentication System is running!"
    }


@app.get("/health")
def health_check():
    database_conneccted = True
    cache_connected = True

    if database_conneccted and cache_connected:
        return {
            "status" : "healthy",
            "database" : "connected",
            "cache" : "connected"
        }
    
    return {
        "status": "un-healthy"
    }

@app.get("/feature")
def feature_check():
    return {
        "feature1": "This is a feature endpoint."
    }
