# How to Run CareerAstra

Complete step-by-step guide to set up and run the CareerAstra application from scratch.

---

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Initial Setup](#initial-setup)
3. [Backend Configuration](#backend-configuration)
4. [Frontend Configuration](#frontend-configuration)
5. [Database Setup](#database-setup)
6. [Running the Application](#running-the-application)
7. [Verification & Testing](#verification--testing)
8. [Troubleshooting](#troubleshooting)
9. [Production Deployment](#production-deployment)

---

## Prerequisites

### Required Software

Before starting, ensure you have the following installed on your system:

#### 1. Node.js (v18 or higher)
- **Download**: [https://nodejs.org/](https://nodejs.org/)
- **Verify Installation**:
  ```bash
  node --version
  npm --version
  ```
- **Expected Output**: Node.js v18.x.x or higher, npm v9.x.x or higher

#### 2. Python (v3.10 or higher)
- **Download**: [https://www.python.org/downloads/](https://www.python.org/downloads/)
- **Verify Installation**:
  ```bash
  python --version
  pip --version
  ```
- **Expected Output**: Python 3.10.x or higher, pip 23.x.x or higher

#### 3. Git
- **Download**: [https://git-scm.com/downloads](https://git-scm.com/downloads)
- **Verify Installation**:
  ```bash
  git --version
  ```

#### 4. PostgreSQL Database Access
- **Option A**: Neon DB (Recommended - Serverless PostgreSQL)
  - Sign up at [https://neon.tech/](https://neon.tech/)
  - Create a new project
  - Copy the connection string
- **Option B**: Local PostgreSQL Installation
  - Download from [https://www.postgresql.org/download/](https://www.postgresql.org/download/)
  - Create a database named `careerastra`

### Required API Keys

#### Google Gemini API Key
1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the generated API key
5. **Important**: Keep this key secure and never commit it to version control

---

## Initial Setup

### Step 1: Clone or Download the Repository

If using Git:
```bash
git clone <repository-url>
cd careerAstra
```

If downloading as ZIP:
1. Extract the ZIP file
2. Open terminal/command prompt in the extracted folder

### Step 2: Verify Project Structure

Ensure you have the following structure:
```
careerAstra/
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   ├── config/
│   ├── models/
│   ├── routes/
│   ├── services/
│   └── scripts/
├── pages/
├── components/
├── services/
├── package.json
└── vite.config.ts
```

---

## Backend Configuration

### Step 1: Navigate to Backend Directory

```bash
cd backend
```

### Step 2: Create Virtual Environment

**Windows:**
```bash
python -m venv venv
```

**Linux/Mac:**
```bash
python3 -m venv venv
```

### Step 3: Activate Virtual Environment

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

**Verification**: Your terminal prompt should show `(venv)` prefix.

### Step 4: Install Python Dependencies

```bash
pip install -r requirements.txt
```

**Expected Output**: All packages install successfully. This may take 5-10 minutes.

**Key Packages Installed**:
- Flask 3.0.0
- SQLAlchemy 2.0.44
- Flask-JWT-Extended 4.6.0
- Google Generative AI
- HuggingFace Transformers
- Scikit-learn
- Pandas & NumPy

### Step 5: Create Environment Variables File

Create a `.env` file in the `backend` directory:

**Windows:**
```cmd
type nul > .env
```

**Linux/Mac:**
```bash
touch .env
```

### Step 6: Configure Environment Variables

Open `.env` file and add the following:

```env
# Google Gemini API Key (REQUIRED)
GEMINI_API_KEY=your_gemini_api_key_here

# Database Connection (REQUIRED)
# For Neon DB:
DATABASE_URL=postgresql+psycopg://username:password@host/database?sslmode=require

# For Local PostgreSQL:
# DATABASE_URL=postgresql+psycopg://postgres:password@localhost:5432/careerastra

# JWT Secret Key (REQUIRED - Generate a strong random string)
JWT_SECRET_KEY=your_super_secret_jwt_key_minimum_32_characters_long

# Flask Configuration (Optional)
FLASK_ENV=development
PORT=5000
```

**Important Notes**:
- Replace `your_gemini_api_key_here` with your actual Gemini API key
- Replace `DATABASE_URL` with your actual database connection string
- Generate a strong JWT secret key (minimum 32 characters)
- Never commit `.env` file to version control

**Generate JWT Secret Key** (Python):
```python
import secrets
print(secrets.token_urlsafe(32))
```

---

## Frontend Configuration

### Step 1: Navigate to Project Root

```bash
cd ..  # If you're in backend directory
# or
cd careerAstra  # If starting fresh
```

### Step 2: Install Node.js Dependencies

```bash
npm install
```

**Expected Output**: All packages install successfully. This may take 3-5 minutes.

**Key Packages Installed**:
- React 19.2.0
- Vite 6.2.0
- TypeScript 5.8.2
- Tailwind CSS
- Recharts
- Lucide React
- D3.js

### Step 3: Verify Frontend Configuration

Check that `vite.config.ts` exists and is properly configured. No additional configuration needed for development.

---

## Database Setup

### Step 1: Initialize Database Schema

```bash
cd backend
python scripts/init_database.py
```

**Expected Output**:
```
✅ Database initialized successfully
```

This creates all necessary tables:
- `users`
- `student_profiles`
- `assessments`
- `recommendations`
- `exams`
- `scholarships`
- `resources`
- `analytics`

### Step 2: Migrate JSON Data to Database

```bash
python scripts/migrate_json_to_db.py
```

**Expected Output**:
```
✅ Migrated 20+ exams
✅ Migrated 15+ scholarships
✅ Migrated 100+ study resources
✅ Data migration completed successfully
```

This imports:
- Entrance exam data
- Scholarship information
- Study resources

### Step 3: Verify Database Connection

```bash
python -c "from config.database import test_connection; print('✅ Connected!' if test_connection() else '❌ Failed')"
```

**Expected Output**: `✅ Connected!`

---

## Running the Application

### Step 1: Start Backend Server

**Terminal 1 - Backend:**

```bash
cd backend

# Activate virtual environment (if not already activated)
# Windows:
.\venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Start Flask server
python app.py
```

**Expected Output**:
```
2025-12-02 12:00:00 - app - INFO - Starting CareerAstra Backend on port 5000
 * Running on http://0.0.0.0:5000
```

**Verification**:
- Open browser: `http://localhost:5000/api/health`
- Should return JSON with status: "healthy"

### Step 2: Start Frontend Development Server

**Terminal 2 - Frontend:**

```bash
# From project root directory
npm run dev
```

**Expected Output**:
```
  VITE v6.2.0  ready in 500 ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
```

**Verification**:
- Open browser: `http://localhost:5173`
- Should see CareerAstra homepage

### Step 3: Access the Application

Open your web browser and navigate to:
```
http://localhost:5173
```

You should see:
- CareerAstra homepage
- Navigation menu
- Sign In / Sign Up buttons

---

## Verification & Testing

### Test 1: Backend Health Check

```bash
curl http://localhost:5000/api/health
```

**Expected Response**:
```json
{
  "status": "healthy",
  "service": "CareerAstra Backend",
  "version": "1.0.0",
  "ml_system": {...},
  "database": "Connected (PostgreSQL)"
}
```

### Test 2: User Registration

1. Navigate to `http://localhost:5173/#signup`
2. Fill in registration form:
   - Name: Test User
   - Email: test@example.com
   - Password: test123456
   - Grade: 12
   - Stream: Science
3. Click "Create Account"
4. **Expected**: Redirect to dashboard with success message

### Test 3: User Login

1. Navigate to `http://localhost:5173/#signin`
2. Enter credentials:
   - Email: test@example.com
   - Password: test123456
3. Click "Sign In"
4. **Expected**: Redirect to dashboard

### Test 4: Career Assessment

1. Navigate to `http://localhost:5173/#assessment`
2. Fill in profile information
3. Complete assessment questions
4. **Expected**: Receive career recommendations with match scores

### Test 5: API Endpoints

Test key endpoints using Postman or cURL:

**Get Exams:**
```bash
curl http://localhost:5000/api/exams
```

**Get Scholarships:**
```bash
curl http://localhost:5000/api/scholarships
```

**Generate Roadmap:**
```bash
curl -X POST http://localhost:5000/api/generate-roadmap \
  -H "Content-Type: application/json" \
  -d '{"examId": "jee-main", "examDate": "2025-04-15", "profile": {}}'
```

---

## Troubleshooting

### Backend Issues

#### Issue 1: ModuleNotFoundError: flask_jwt_extended

**Solution:**
```bash
cd backend
.\venv\Scripts\pip install Flask-JWT-Extended
```

#### Issue 2: ImportError: no pq wrapper available

**Solution:**
```bash
.\venv\Scripts\pip uninstall psycopg psycopg-binary -y
.\venv\Scripts\pip install "psycopg[binary]"
```

#### Issue 3: Database Connection Failed

**Checklist:**
1. Verify `DATABASE_URL` in `.env` is correct
2. Ensure database is accessible (for Neon DB, check project status)
3. Verify SSL mode is set to `require`
4. Test connection:
   ```bash
   python -c "from config.database import test_connection; test_connection()"
   ```

#### Issue 4: SQLAlchemy AssertionError

**Solution:**
```bash
.\venv\Scripts\pip install --upgrade SQLAlchemy
```

#### Issue 5: Gemini API Errors

**Checklist:**
1. Verify `GEMINI_API_KEY` in `.env` is correct
2. Check API key is active at [Google AI Studio](https://makersuite.google.com/app/apikey)
3. Ensure API key has proper permissions
4. Check API quota limits

### Frontend Issues

#### Issue 1: Port 5173 Already in Use

**Windows Solution:**
```cmd
netstat -ano | findstr :5173
taskkill /PID <process_id> /F
```

**Linux/Mac Solution:**
```bash
lsof -ti:5173 | xargs kill -9
```

**Alternative:** Change port in `vite.config.ts`

#### Issue 2: Module Not Found Errors

**Solution:**
```bash
rm -rf node_modules package-lock.json
npm install
```

#### Issue 3: CORS Errors

**Checklist:**
1. Verify backend is running on `http://localhost:5000`
2. Check `backend/app.py` CORS configuration includes frontend URL
3. Ensure frontend is accessing correct API URL

#### Issue 4: Build Errors

**Solution:**
```bash
npm run build
# Check for specific error messages
# Common fixes:
npm install --save-dev @types/node
npm install --save-dev @types/react
```

### Database Issues

#### Issue 1: Tables Not Created

**Solution:**
```bash
cd backend
python scripts/init_database.py
```

#### Issue 2: Data Migration Failed

**Solution:**
1. Check JSON files exist in `backend/data/`
2. Verify database connection
3. Run migration script again:
   ```bash
   python scripts/migrate_json_to_db.py
   ```

#### Issue 3: Connection Pool Exhausted

**Solution:**
1. Check `config/database.py` pool settings
2. Reduce `pool_size` if needed
3. Restart backend server

### General Issues

#### Issue 1: Virtual Environment Not Activating

**Windows PowerShell:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\venv\Scripts\Activate.ps1
```

#### Issue 2: Python Version Mismatch

**Solution:**
- Ensure Python 3.10+ is installed
- Use `python3` instead of `python` on Linux/Mac
- Verify: `python --version`

#### Issue 3: Node Version Mismatch

**Solution:**
- Install Node.js v18 or higher
- Use `nvm` (Node Version Manager) to switch versions
- Verify: `node --version`

---

## Production Deployment

### Backend Deployment

#### Option 1: Using Gunicorn (Recommended)

```bash
cd backend
.\venv\Scripts\pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

#### Option 2: Using uWSGI

```bash
pip install uwsgi
uwsgi --http :5000 --wsgi-file app.py --callable app
```

#### Environment Variables for Production

```env
FLASK_ENV=production
GEMINI_API_KEY=your_production_key
DATABASE_URL=your_production_database_url
JWT_SECRET_KEY=your_production_jwt_secret
ALLOWED_ORIGINS=https://your-domain.com
```

### Frontend Deployment

#### Build for Production

```bash
npm run build
```

This creates a `dist/` folder with optimized production files.

#### Deploy to Static Hosting

**Option 1: Vercel**
```bash
npm install -g vercel
vercel
```

**Option 2: Netlify**
```bash
npm install -g netlify-cli
netlify deploy --prod
```

**Option 3: GitHub Pages**
```bash
npm install -g gh-pages
npm run build
gh-pages -d dist
```

### Database Production Setup

1. Use production-grade PostgreSQL (AWS RDS, Google Cloud SQL, etc.)
2. Enable connection pooling
3. Set up automated backups
4. Configure monitoring and alerts
5. Use environment-specific connection strings

### Security Checklist

- [ ] Change default JWT secret key
- [ ] Use HTTPS in production
- [ ] Enable CORS only for trusted domains
- [ ] Set up rate limiting
- [ ] Enable database SSL connections
- [ ] Use environment variables for all secrets
- [ ] Set up logging and monitoring
- [ ] Configure firewall rules
- [ ] Enable API key rotation
- [ ] Set up automated backups

---

## Quick Start Summary

For experienced developers, here's the condensed setup:

```bash
# 1. Backend
cd backend
python -m venv venv
.\venv\Scripts\activate  # Windows
pip install -r requirements.txt
# Create .env with GEMINI_API_KEY, DATABASE_URL, JWT_SECRET_KEY
python scripts/init_database.py
python scripts/migrate_json_to_db.py
python app.py

# 2. Frontend (new terminal)
cd ..
npm install
npm run dev

# 3. Access
# Open http://localhost:5173
```

---

## Additional Resources

- **Backend API Documentation**: See `PROJECT_DOCUMENTATION.md`
- **Database Schema**: Check `backend/models/` directory
- **API Endpoints**: See `README.md` or `backend/app.py`
- **Frontend Components**: See `pages/` and `components/` directories

---

## Support

If you encounter issues not covered in this guide:

1. Check the error logs in terminal
2. Verify all prerequisites are installed correctly
3. Ensure all environment variables are set
4. Review the troubleshooting section above
5. Check GitHub issues (if applicable)
6. Contact the development team

---

**Last Updated**: December 2025
**Version**: 1.0.0

