from fastapi import FastAPI
from app.api_routes import router

app = FastAPI(title="India CSP Coloring")

app.include_router(router)