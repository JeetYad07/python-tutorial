from fastapi import FastAPI
from app.routes.issue import router as issue_router
from app.middleware.timer import timing_middleware
app = FastAPI()

app.middleware('http')(timing_middleware)

app.include_router(issue_router)
