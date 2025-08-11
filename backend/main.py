import uvicorn
from fastapi import FastAPI, Request, staticfiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from api import router as api_router
import os
app = FastAPI()
''' This shits not Really needed if we are serving the Page from the same endpoint.
    Cors is if the Frontend is on a different Origin from the endpoint it is requesting from.
    Origin: protocol+domain+port.
    It to Handle OPTIONS request and Same-origin Policy.
    If the backend replies with the right CORS headers 
    (like "Access-Control-Allow-Origin": "http://myfrontend.com"), 
    then the browser lets your JS call go through.
    '''
origins = [
   "http://192.168.211.:8000",
   "http://localhost",
   "http://localhost:8080",
   "http://127.0.0.1:8000/"
]

app.add_middleware(
   CORSMiddleware,
   allow_origins=origins,
   allow_credentials=True,
   allow_methods=["*"],
   allow_headers=["*"],
)


templates_path = os.path.join(os.path.dirname(__file__),"..","templates")
static_path = os.path.join(os.path.dirname(__file__),"..","static")

templates = Jinja2Templates(directory=templates_path)

app.mount("/static", staticfiles.StaticFiles(directory=static_path), name="static")
import time

app.include_router(api_router,prefix="/api",tags=["Api"])

@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()

    # Log request details
    print(f"➡️ {request.method} {request.url}")
    print(f"Headers: {request.headers}")
    if request.query_params:
        print(f"Query Params: {request.query_params}")

    # Process request
    response = await call_next(request)

    # Log response time
    duration = time.time() - start_time
    print(f"✅ Completed in {duration:.2f}s")

    return response

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request,
                                                       "title": "Home"})

@app.get("/home",response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("home.html",{"request":request})

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1",port=8000,reload=True)