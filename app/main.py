from fastapi import FastAPI

app = FastAPI(
    title="Secure AI Employee Portal",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "application": "Secure AI Employee Portal",
        "version": "0.1.0"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}
