# 📡 API Reference Manual

This manual provides detailed specifications for the DocuMindAI REST API. All requests, except for the authentication branch, require a valid `Authorization: Bearer <JWT>` header.

---

## 1. Authentication (`/api/auth`)

### POST `/signup`
Initiates a new user registration.
- **Request Body**: `{ "email": "str", "password": "str" }`
- **Response (200)**: `{ "message": "OTP sent to your email", "email": "str" }`
- **Notes**: Generates a six-digit OTP and sends it through the configured SMTP server.

### POST `/verify-otp`
Validates the email OTP and finalizes registration.
- **Request Body**: `{ "otp": "str" }`
- **Response (200)**: `{ "token": "JWT", "user": { ... } }`

### POST `/login`
Authenticates a user and issues a session token.
- **Request Body**: `{ "email": "str", "password": "str" }`
- **Response (200)**: `{ "token": "JWT", "user": { ... } }`

---

## 2. Document Management

### POST `/api/upload`
Processes a new research PDF and triggers the AI pipeline.
- **Content-Type**: `multipart/form-data`
- **Fields**: `file` (Binary)
- **Response (200)**: `{ "message": "PDF uploaded and processed", "note_id": "UUID" }`
- **Constraints**: 5MB limit; 5 uploads per 24h.

---

## 3. Intelligence & Interaction

### POST `/api/chat`
Performs a semantic query against a specific document.
- **Request Body**: `{ "note_id": "UUID", "message": "str" }`
- **Response (200)**: `{ "answer": "str", "context": [...] }`
- **Engine**: RAG (Pinecone + Gemini)

### GET `/api/notes/<note_id>/chat-history`
Retrieves the contextual memory of a specific conversation.
- **Response (200)**: `[ { "role": "user", "msg": "..." }, ... ]`

---

## 4. Notes & Export

### GET `/api/notes`
Returns a collection of all notes owned by the authenticated user.

### GET `/api/notes/<note_id>/export`
Generates a downloadable high-end PDF summary and chat history.
- **Response (200)**: Binary PDF Stream.
