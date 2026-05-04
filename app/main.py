from fastapi import FastAPI
from app.modules.etl import etl_controller


app = FastAPI(
    title="ETL Pipeline API",
    description="APIs for Extract-Transform-Load (ETL), OCR, parsing, chunking and embeddings",
    version="1.0.0",
    docs_url="/api",        # Swagger UI
    redoc_url="/redoc"       # Optional docs
)

# Register router (THIS = module wiring)
app.include_router(etl_controller.router)

@app.on_event("startup")
def startup_event():
    print("🚀 Server is running on http://127.0.0.1:8000")
    print("📄 Swagger Docs: http://127.0.0.1:8000/api")


@app.get("/")
def root():
    return {"message": "python is working fine"}

# Entry point of your app

# Creates FastAPI instance
# Registers routes
# Starts everything

# its like same as the  """main.ts """"