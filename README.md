# CareerAstra 🚀

**AI-Powered Career Guidance Platform for Indian Students**

CareerAstra is an intelligent career counseling system that helps students discover their ideal career paths through AI-powered assessments, personalized recommendations, and comprehensive resources for entrance exams, scholarships, and study roadmaps.

---

## 📚 Documentation

- **[HOW_TO_RUN.md](HOW_TO_RUN.md)** - Complete setup and running guide
- **[PROJECT_DOCUMENTATION.md](PROJECT_DOCUMENTATION.md)** - Comprehensive technical documentation (IEEE format)

---

## 📋 Quick Links

- [Features](#features)
- [Technology Stack](#technology-stack)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [API Overview](#api-overview)

---

## ✨ Features

### 🎯 Core Features

- **AI-Powered Career Assessment**: Progressive question generation using Google Gemini AI
- **Hybrid Recommendation System**: Combines ML models, HuggingFace transformers, and Gemini AI
- **Personalized Career Matching**: Match scores based on academic profile, interests, and cognitive analysis
- **Entrance Exam Database**: Comprehensive database of 20+ Indian entrance exams with eligibility, dates, and patterns
- **Scholarship Finder**: Filter scholarships based on student profile and eligibility criteria
- **AI Study Roadmap Generator**: Personalized month-by-month study plans for target exams
- **College Finder**: Search and filter government colleges by district, course, and location
- **User Authentication**: Secure JWT-based authentication with user profiles
- **Interactive Visualizations**: Career network graphs and match score charts

### 🧠 AI & ML Capabilities

- **Progressive Question Generation**: Adaptive questions that evolve based on previous answers
- **Cognitive Profiling**: AI analysis of thinking style, hidden talents, and motivations
- **Emotion Analysis**: NLP-based emotion extraction from passion text
- **Subject-Career Alignment**: Strict filtering to ensure relevant recommendations (e.g., Commerce students won't get Doctor recommendations)
- **Hybrid Scoring**: Weighted combination of ML predictions (70%) and AI insights (30%)

---

## 🛠 Technology Stack

### Frontend
- **React 19.2** with TypeScript
- **Vite 6.2** - Build tool and dev server
- **Tailwind CSS** - Utility-first CSS framework
- **Recharts** - Data visualization library
- **Lucide React** - Icon library
- **D3.js** - Advanced data visualization

### Backend
- **Flask 3.0** - Python web framework
- **SQLAlchemy 2.0** - ORM for database operations
- **PostgreSQL (Neon DB)** - Serverless PostgreSQL database
- **Flask-JWT-Extended** - JWT authentication
- **Google Gemini AI** - Large language model for question generation and recommendations
- **HuggingFace Transformers** - NLP models for emotion analysis
- **Scikit-learn** - Machine learning models
- **Pandas & NumPy** - Data processing

### Database
- **Neon PostgreSQL** - Serverless PostgreSQL with connection pooling
- **SQLAlchemy ORM** - Database abstraction layer

---

## 📦 Prerequisites

Before you begin, ensure you have the following installed:

- **Node.js** (v18 or higher) - [Download](https://nodejs.org/)
- **Python** (v3.10 or higher) - [Download](https://www.python.org/)
- **PostgreSQL** (or Neon DB account) - [Neon DB](https://neon.tech/)
- **Git** - [Download](https://git-scm.com/)

### API Keys Required

- **Google Gemini API Key** - [Get API Key](https://makersuite.google.com/app/apikey)

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd careerAstra
```

### 2. Backend Setup

#### Create Virtual Environment

```bash
cd backend
python -m venv venv
```

#### Activate Virtual Environment

**Windows:**
```bash
.\venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

#### Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Frontend Setup

```bash
# From project root
npm install
```

---

## ⚙️ Configuration

### 1. Environment Variables

Create a `.env` file in the `backend` directory:

```env
# Google Gemini API
GEMINI_API_KEY=your_gemini_api_key_here

# Database (Neon PostgreSQL)
DATABASE_URL=postgresql://user:password@host/database?sslmode=require

# JWT Secret Key (generate a strong random string)
JWT_SECRET_KEY=your_super_secret_jwt_key_here

# Flask Configuration
FLASK_ENV=development
PORT=5000
```

### 2. Database Configuration

The project uses **Neon DB** (serverless PostgreSQL). Update the `DATABASE_URL` in `.env` with your Neon connection string.

**Default connection string format:**
```
postgresql://username:password@host/database?sslmode=require
```

---

## 🚀 Quick Start

### Prerequisites
- Node.js v18+
- Python 3.10+
- PostgreSQL (or Neon DB account)
- Google Gemini API Key

### Installation

**Backend:**
```bash
cd backend
python -m venv venv
.\venv\Scripts\activate  # Windows
pip install -r requirements.txt
# Create .env file with GEMINI_API_KEY, DATABASE_URL, JWT_SECRET_KEY
python scripts/init_database.py
python scripts/migrate_json_to_db.py
python app.py
```

**Frontend:**
```bash
npm install
npm run dev
```

**For detailed setup instructions, see [HOW_TO_RUN.md](HOW_TO_RUN.md)**

---

## 📁 Project Structure

```
careerAstra/
├── backend/                 # Flask backend
│   ├── app.py              # Main Flask application
│   ├── config/             # Configuration files
│   │   └── database.py     # Database configuration
│   ├── models/             # SQLAlchemy ORM models
│   │   ├── user.py         # User model
│   │   ├── profile.py      # Student profile model
│   │   ├── assessment.py   # Assessment model
│   │   ├── recommendation.py
│   │   ├── exam.py
│   │   ├── scholarship.py
│   │   ├── resource.py
│   │   └── analytics.py
│   ├── routes/             # API routes
│   │   └── auth.py         # Authentication routes
│   ├── services/           # Business logic
│   │   ├── gemini_service.py      # Gemini AI integration
│   │   ├── hybrid_recommender.py  # Hybrid ML+AI system
│   │   ├── ml_models.py           # ML model training
│   │   ├── exam_service_db.py     # Exam service (DB-backed)
│   │   ├── roadmap_generator.py   # AI roadmap generation
│   │   └── college_service.py     # College search
│   ├── repositories/       # Data access layer
│   ├── scripts/            # Utility scripts
│   │   ├── init_database.py
│   │   └── migrate_json_to_db.py
│   ├── data/               # JSON data files
│   │   ├── entrance_exams.json
│   │   ├── scholarships.json
│   │   └── study_resources.json
│   └── requirements.txt    # Python dependencies
│
├── pages/                   # React pages
│   ├── Home.tsx
│   ├── Assessment.tsx
│   ├── Dashboard.tsx
│   ├── SignIn.tsx
│   ├── SignUp.tsx
│   ├── Profile.tsx
│   ├── Exams.tsx
│   ├── Roadmap.tsx
│   ├── Scholarships.tsx
│   ├── Colleges.tsx
│   └── Timeline.tsx
│
├── components/             # React components
│   ├── Layout.tsx         # Main layout with navbar
│   └── Visualizations.tsx # Charts and graphs
│
├── services/               # Frontend services
│   ├── authService.ts     # Authentication service
│   └── geminiService.ts   # Gemini client (if needed)
│
├── App.tsx                 # Main React app
├── index.tsx               # React entry point
├── package.json            # Node.js dependencies
├── vite.config.ts          # Vite configuration
└── README.md               # This file
```

---

## 🔌 API Overview

### Main Endpoints

**Authentication**: `/api/auth/*` (register, login, profile)  
**Career Assessment**: `/api/generate-question-set`, `/api/get-recommendations`  
**Exams & Scholarships**: `/api/exams/*`, `/api/scholarships`  
**Study Resources**: `/api/resources`, `/api/generate-roadmap`  
**Colleges**: `/api/colleges/*`

**For complete API documentation, see [PROJECT_DOCUMENTATION.md](PROJECT_DOCUMENTATION.md)**

---

## 🗄 Database Setup

Run initialization scripts:
```bash
cd backend
python scripts/init_database.py
python scripts/migrate_json_to_db.py
```

**For detailed troubleshooting, see [HOW_TO_RUN.md](HOW_TO_RUN.md)**

---

## 📖 Additional Resources

- **Setup Guide**: [HOW_TO_RUN.md](HOW_TO_RUN.md) - Complete installation and running instructions
- **Technical Documentation**: [PROJECT_DOCUMENTATION.md](PROJECT_DOCUMENTATION.md) - Comprehensive system documentation
- **Backend README**: [backend/README.md](backend/README.md) - Backend-specific information

---

## 🤝 Contributing

Contributions are welcome! Please follow the standard fork-and-pull-request workflow.

---

## 📄 License

This project is licensed under the MIT License.

---

## 🙏 Acknowledgments

- Google Gemini AI for question generation and recommendations
- HuggingFace for NLP models
- Neon DB for serverless PostgreSQL
- All open-source contributors

---

**Built with ❤️ for Indian students seeking career clarity**
