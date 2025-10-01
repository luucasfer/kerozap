import uvicorn
from fastapi import FastAPI
from routes import whatsapp_router

app = FastAPI(title="Kerozap - O seu agregador de comprinhas")

app.include_router(whatsapp_router.router, tags=["Kerozap"])

if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8002)