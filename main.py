from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes import router

app = FastAPI(
    title="AI Presentation Generator",
    description="Generate PowerPoint presentations from a topic using AI",
)

# CORS middleware — same pattern as your LeaveIQ main.py
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],    # Allow all origins (no frontend yet, so this is fine)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes — same as app.include_router(ai_routes.router) in LeaveIQ
app.include_router(router)


@app.get("/")
def home():
    return {"message": "AI Presentation Generator API"}
