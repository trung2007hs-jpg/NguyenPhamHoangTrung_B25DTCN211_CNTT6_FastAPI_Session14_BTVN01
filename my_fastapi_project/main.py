from fastapi import FastAPI
from app.routers.product import router 

app = FastAPI(title='Product Management API')

@app.get('/')
def start():
    return {
        'message': 'API is running'
    }
    
app.include_router(router)