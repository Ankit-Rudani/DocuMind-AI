# DocuMindAI

DocuMindAI is a Flask-based AI study assistant that uploads PDFs, extracts text,
creates AI summaries, stores searchable vectors in Pinecone, and lets users chat
with their documents.

## Tech Stack

- Backend: Flask, Python
- Database: MongoDB
- Authentication: JWT with SMTP email OTP during signup
- AI: Google Gemini, Hugging Face embeddings
- Vector search: Pinecone
- File storage: Cloudinary
- Frontend: HTML, CSS, JavaScript

## Quick Start

1. Install dependencies.

```bash
pip install -r requirements.txt
```

2. Configure `.env`.

```env
MONGODB_URI=mongodb://localhost:27017/documindai
GOOGLE_API_KEY=
HUGGINGFACE_API_KEY=
HUGGINGFACEHUB_API_TOKEN=
CLOUDINARY_CLOUD_NAME=
CLOUDINARY_API_KEY=
CLOUDINARY_API_SECRET=
JWT_SECRET=
PINECONE_API_KEY=
PINECONE_INDEX_NAME=documindai
FLASK_ENV=development
FLASK_DEBUG=True
FLASK_SECRET_KEY=
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=
SMTP_PASSWORD=
SMTP_SENDER=
```

3. Start MongoDB locally or point `MONGODB_URI` at your MongoDB deployment.

4. Optionally initialize indexes.

```bash
mongosh "mongodb://localhost:27017/documindai" database_mongodb.js
```

5. Run the app.

```bash
python app.py
```

Open `http://localhost:5000`.

## Project Structure

```text
app.py                Main Flask application
database_mongodb.js   MongoDB index setup
requirements.txt      Python dependencies
setup.py              Setup and verification helper
send_email.py         SMTP utility for MongoDB users
templates/            HTML templates
static/               PWA and SEO assets
```

## Core API

```text
POST /api/auth/signup       Send signup OTP by SMTP
POST /api/auth/verify-otp   Verify OTP and create account
POST /api/auth/login        Login and return JWT
POST /api/upload            Upload and process PDF
POST /api/chat              Ask questions about a note
GET  /api/notes             List user notes
GET  /api/notes/<id>/export Export note summary and chat history as PDF
```
