from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, EmailStr
from typing import List, Optional
from pathlib import Path

app = FastAPI(title="Yashwanth Portfolio API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict this to your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Link(BaseModel):
    label: str
    url: str

class ExperienceItem(BaseModel):
    company: str
    role: str
    location: str
    start: str
    end: str
    bullets: List[str]

class EducationItem(BaseModel):
    institution: str
    location: str
    degree: str
    start: str
    end: str
    details: Optional[str] = None

class ProjectItem(BaseModel):
    title: str
    bullets: List[str]

class PublicationItem(BaseModel):
    title: str
    role: str
    year: str
    bullets: List[str]

class Resume(BaseModel):
    name: str
    location: str
    phone: str
    email: EmailStr
    links: List[Link]
    summary: Optional[str] = None
    skills: List[str]
    experience: List[ExperienceItem]
    education: List[EducationItem]
    projects: List[ProjectItem]
    publications: List[PublicationItem]

RESUME_DATA: Resume = Resume(
    name="YASHWANTH J",
    location="Bengaluru, India",
    phone="(+91) 6300054804",
    email="yashwanthyash1406@gmail.com",
    links=[
        Link(label="LinkedIn", url="https://www.linkedin.com/in/jyashwanth-23b946202/"),
        Link(label="GitHub", url="https://github.com/jy2723"),
    ],
    summary=(
        "Software Engineer building AI-powered and full-stack systems. Experience with FastAPI, Flask, "
        "Django, React, vector databases, and deploying GenAI solutions with CI/CD and Docker."
    ),
    skills=[
        "Python (Flask, FastAPI, Django)",
        "JavaScript (React.js)",
        "HTML5, CSS3",
        "RESTful APIs, Microservices",
        "Databases: MySQL, PostgreSQL, MongoDB, Qdrant, FAISS, MariaDB",
        "Generative AI & NLP: GPT, Transformers, LangChain, RAG, Prompt Engineering, LoRA, PEFT",
        "ML/DL: PyTorch, TensorFlow, Keras, Scikit-learn, XGBoost, Hugging Face Transformers, OpenCV, ONNX",
        "Cloud & DevOps: AWS, GCP, Docker, Git, CI/CD",
        "Testing: PyTest, Integration Testing, API Testing"
    ],
    experience=[
        ExperienceItem(
            company="AU SMALL FINANCE BANK",
            role="Software Engineer I",
            location="Bengaluru, India",
            start="Jul 2024",
            end="Present",
            bullets=[
                "Built and deployed full-stack apps using Python (Flask, FastAPI, Django), React, MongoDB, SQL.",
                "Replaced manual workflows with digital tools/APIs, increasing data accuracy by 95%.",
                "Developed LLM-based RAG chatbots and document intelligence systems with LangChain and Transformers.",
                "Implemented LLaMA 11B Vision model for real-time KYC document verification, automating 90% of KYC.",
                "Integrated GenAI and full-stack systems into production using CI/CD, Docker, and secure API frameworks."
            ],
        ),
        ExperienceItem(
            company="AU SMALL FINANCE BANK",
            role="Software Engineering Intern",
            location="Bengaluru, India",
            start="Apr 2024",
            end="Jul 2024",
            bullets=[
                "Designed and deployed CRM web applications with Flask, React, MongoDB, SQL.",
                "Improved scalability, security, and user experience; enhanced customer data management and efficiency.",
            ],
        ),
    ],
    education=[
        EducationItem(
            institution="SRM Institute of Science and Technology",
            location="Chennai, IN",
            degree="B.E. CSE (Cyber Security specialization)",
            start="2020",
            end="2024",
            details="CGPA: 9.08",
        ),
        EducationItem(
            institution="Narayana Junior College",
            location="Hyderabad, IN",
            degree="Intermediate",
            start="2018",
            end="2020",
            details="Percentage: 95.1",
        ),
    ],
    projects=[
        ProjectItem(
            title="Enterprise Document Search Bot",
            bullets=[
                "RAG chatbot using LLaMA, BAAI embeddings, HF Transformers, Qdrant as vector store.",
                "Full-stack web interface for uploads and natural language queries.",
                "Integrated FastAPI backend for ingestion and semantic search, reducing lookup time by 90%.",
            ],
        ),
        ProjectItem(
            title="Gold Loan Renewal Automation via WhatsApp",
            bullets=[
                "End-to-end flow using WhatsApp Business API, FastAPI, MySQL for stateful sessions.",
                "Automated document submission, verification, and renewal confirmation.",
            ],
        ),
        ProjectItem(
            title="AI-Powered Document Verification System",
            bullets=[
                "Fine-tuned LLaMA 11B Vision with LoRA/PEFT for PAN/Aadhaar/Passport verification.",
                "Preprocessing and augmentation pipeline for robust performance on low-quality scans.",
                "Deployed into KYC workflows, reducing manual efforts by 80%+.",
            ],
        ),
        ProjectItem(
            title="Digital Document Registry & Incentive Tracking",
            bullets=[
                "Internal web apps using Flask, MongoDB, and JavaScript to replace manual registers.",
                "Real-time productivity tracking and incentive module, boosting productivity to 90%+.",
            ],
        ),
        ProjectItem(
            title="AI-Enabled Debt Collection Voice Assistant",
            bullets=[
                "Voice bot using Whisper (STT), LLaMA 3 18B (LLM), Indic Parler & ElevenLabs (TTS).",
                "Backend with FastAPI and Twilio; real-time conversational control and call summaries.",
            ],
        ),
    ],
    publications=[
        PublicationItem(
            title="Enhancing ROV Navigation with Object Detection Using YOLOv8 and Conv2D Layer",
            role="Co-author",
            year="2024",
            bullets=[
                "Proposed underwater object detection approach with YOLOv8 and Conv2D for ROV navigation.",
                "Demonstrated improved navigation accuracy and efficiency in real-world scenarios.",
            ],
        )
    ],
)

@app.get("/api/resume", response_model=Resume)
async def get_resume():
    return RESUME_DATA

class ContactMessage(BaseModel):
    name: str
    email: EmailStr
    message: str

@app.post("/api/contact")
async def contact(message: ContactMessage):
    # In a real app, send email or store in DB
    return {"status": "ok", "received": message.dict()}

@app.get("/")
async def root():
    return {"service": "Yashwanth Portfolio API", "docs": "/docs"}

# Serve built frontend if available
DIST_DIR = Path(__file__).resolve().parent.parent / "frontend" / "dist"
if DIST_DIR.exists():
    app.mount("/", StaticFiles(directory=str(DIST_DIR), html=True), name="frontend")
