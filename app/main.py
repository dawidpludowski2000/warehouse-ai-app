# Punkt wejścia do aplikacji FastAPI.
# Tworzy instancję aplikacji i rejestruje wszystkie endpointy (routery).
#główny plik mojego fastapi, odpowiedzialny za głowne endpointy i przekazywanie ich do obiektu app

from dotenv import load_dotenv
load_dotenv()


from fastapi import FastAPI

from app.api.healthcheck import router as healthcheck
from app.api.users_routes import router as users_routes
from app.api.auth_routes import router as auth_routes
from app.api.supplier_routes import router as supplier_routes
from app.api.stocks_routes import router as stock_routes
from app.api.category_routes import router as category_routes
from app.api.products_routes import router as products_routes
from app.api.location_routes import router as location_routes
from app.api.ai.chat_routes import router as chat_routes
from app.api.ai.report_routes import router as report_routes

# Tworzenie głównej instancji aplikacji FastAPI
app = FastAPI()

app.include_router(healthcheck)
app.include_router(users_routes)
app.include_router(auth_routes)
app.include_router(supplier_routes)
app.include_router(stock_routes)
app.include_router(category_routes)
app.include_router(products_routes)
app.include_router(location_routes)
app.include_router(chat_routes)
app.include_router(report_routes)




