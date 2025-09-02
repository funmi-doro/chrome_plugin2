from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from starlette.templating import Jinja2Templates
from starlette.middleware.cors import CORSMiddleware

app = FastAPI()

# CORS to allow the extension to access the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

# Shared mock context
MOCK_USER = {
    "name": "Jane Doe",
    "email": "jane@example.com",
    "avatar_url": "/static/logo.svg",
}

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "user": MOCK_USER})

@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request, "user": MOCK_USER})

@app.post("/login/google", response_class=HTMLResponse)
async def login_google():
    return HTMLResponse("<div class='text-green-700'>Mock Google auth successful for jane@example.com</div>")

@app.post("/login/email", response_class=HTMLResponse)
async def login_email(email: str = Form(...), password: str = Form(...)):
    return HTMLResponse(f"<div class='text-green-700'>Signed in as {email} (mock)</div>")

@app.get("/settings", response_class=HTMLResponse)
async def settings_page(request: Request):
    mock_settings = {
        "job_alerts": True,
        "preferred_locations": ["Remote", "New York"],
        "salary_range": "120k-160k",
    }
    return templates.TemplateResponse("settings.html", {"request": request, "user": MOCK_USER, "settings": mock_settings})

@app.post("/settings/save", response_class=HTMLResponse)
async def settings_save(job_alerts: str = Form("true"), preferred_locations: str = Form("Remote"), salary_range: str = Form("120k-160k")):
    return HTMLResponse("<div class='text-blue-700'>Settings saved (mock)</div>")

@app.get("/company-profile", response_class=HTMLResponse)
async def company_profile(request: Request, url: str = "https://example.com"):  # url from active tab
    mock_company = {
        "name": "Acme Corp",
        "website": url,
        "industry": "FinTech",
        "size": "500-1000",
        "founded": 2015,
        "values": ["Customer-obsessed", "Bias for action", "Inclusive"],
        "ratings": {"culture": 4.2, "work_life_balance": 4.0, "diversity": 4.4},
        "summary": "Acme Corp builds payment infrastructure for marketplaces and SMBs.",
        "signals": [
            "Recently raised Series C",
            "Glassdoor CEO approval 92%",
            "Active on OSS and engineering blogs",
        ],
    }
    return templates.TemplateResponse("company_profile.html", {"request": request, "user": MOCK_USER, "company": mock_company})

@app.get("/job-profile", response_class=HTMLResponse)
async def job_profile(request: Request, url: str = "https://job.example.com/123"):  # url from active tab
    # Mock extraction of job metadata
    mock_job = {
        "title": "Senior Backend Engineer",
        "company": "Acme Corp",
        "location": "Remote - US",
        "employment_type": "Full-time",
        "posted": "3 days ago",
        "tech_stack": ["Python", "FastAPI", "PostgreSQL", "AWS"],
        "experience": "5+ years",
        "compensation": "Base $160k-$190k + equity",
        "description": "You will design and build scalable APIs and data pipelines...",
    }
    job_match = {
        "match_score": 0.82,
        "highlights": [
            "Your experience with FastAPI aligns strongly",
            "Compensation range matches your preference",
            "Remote-friendly policies",
        ],
        "gaps": [
            "Limited experience with AWS Lambda",
        ],
        "recommendations": [
            "Brush up on event-driven architectures",
            "Prepare examples of scaling async APIs",
        ],
    }
    return templates.TemplateResponse("job_profile.html", {
        "request": request,
        "user": MOCK_USER,
        "job": mock_job,
        "job_match": job_match,
        "source_url": url,
    })

# HTMX endpoints to simulate actions
@app.post("/action/apply")
async def action_apply():
    return HTMLResponse("<div class='text-green-600'>Application queued! We'll draft a tailored note.</div>")

@app.post("/action/save")
async def action_save():
    return HTMLResponse("<div class='text-blue-600'>Saved to your tracker.</div>")

@app.post("/action/follow-company")
async def action_follow_company():
    return HTMLResponse("<div class='text-purple-600'>Following company updates.</div>")