from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from dotenv import load_dotenv
from groq import Groq

import os

from app.agents.router_agent import RouterAgent
from app.agents.faq_agent import FAQAgent
from app.agents.billing_agent import BillingAgent
from app.agents.shipping_agent import ShippingAgent
from app.agents.technical_agent import TechnicalAgent

# ==========================
# Load Environment Variables
# ==========================

load_dotenv()

# ==========================
# FastAPI App
# ==========================

app = FastAPI()

# Static Files

app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Templates

templates = Jinja2Templates(directory="app/templates")

# ==========================
# Groq Client
# ==========================

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# ==========================
# Agents
# ==========================

router = RouterAgent(client)

faq_agent = FAQAgent(client)

billing_agent = BillingAgent(client)

shipping_agent = ShippingAgent(client)

technical_agent = TechnicalAgent(client)

# ==========================
# Chat History
# ==========================

chat_history = []

# ==========================
# Helper Function
# ==========================


def get_response(agent, query):

    if agent == "FAQ":
        return faq_agent.answer(query)

    elif agent == "BILLING":
        return billing_agent.answer(query)

    elif agent == "SHIPPING":
        return shipping_agent.answer(query)

    elif agent == "TECHNICAL":
        return technical_agent.answer(query)

    return "Sorry, I couldn't determine the correct department."


# ==========================
# Routes
# ==========================

@app.get("/", response_class=HTMLResponse)
def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "history": chat_history
        }
    )
@app.get("/about", response_class=HTMLResponse)
def about(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="about.html"
    )

@app.get("/health")
def health():

    return {
        "status": "Running Successfully"
    }


@app.get("/route")
def route(query: str):

    selected = router.route(query)

    return {
        "query": query,
        "selected_agent": selected
    }


@app.get("/chat")
def chat(query: str):

    selected = router.route(query)

    answer = get_response(selected, query)

    return {
        "query": query,
        "selected_agent": selected,
        "response": answer
    }


@app.get("/chat-ui", response_class=HTMLResponse)
def chat_ui(request: Request, query: str):

    selected = router.route(query)

    answer = get_response(selected, query)

    chat_history.append({
        "query": query,
        "agent": selected,
        "response": answer
    })

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "history": chat_history
        }
    )


@app.get("/clear-chat")
def clear_chat():

    chat_history.clear()

    return RedirectResponse(
        url="/",
        status_code=302
    )