# Smart Kitchen Application

A full-stack application for managing kitchen inventory, meal planning, and shopping lists.

## Features

- User authentication (Login/Signup)
- Protected routes - only authenticated users can access pages
- SQLite database for user management
- JWT token-based authentication

## Setup Instructions

### Backend Setup (Python/Flask)

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Run the Flask backend server:
```bash
python backend/app.py
```

The backend will run on `http://localhost:5000` and automatically create the SQLite database on first run.

### Frontend Setup (React/Vite)

1. Install Node.js dependencies (if not already installed):
```bash
npm install
```

2. Run the development server:
```bash
npm run dev
```

The frontend will run on `http://localhost:3000` (or the port specified in vite.config.js).

## Project Structure

```
prj/
├── backend/
│   ├── app.py              # Flask backend server
│   └── kitchen.db          # SQLite database (created automatically)
├── src/
│   ├── components/         # React components
│   │   ├── Login.jsx
│   │   ├── Signup.jsx
│   │   ├── ProtectedRoute.jsx
│   │   └── ...
│   ├── context/
│   │   └── AuthContext.jsx  # Authentication context
│   └── App.jsx              # Main app component
├── requirements.txt         # Python dependencies
└── package.json            # Node.js dependencies
```

## API Endpoints

- `POST /api/signup` - Register a new user
- `POST /api/login` - Authenticate user and get JWT token
- `GET /api/verify` - Verify JWT token (protected)
- `GET /api/health` - Health check

## Authentication Flow

1. User signs up or logs in
2. Backend returns a JWT token
3. Token is stored in localStorage
4. Protected routes check for valid token
5. If token is invalid or missing, user is redirected to login

## Viewing Database Contents

To view all users saved in the database, run:

```bash
python backend/view_database.py
```

This will display all registered users with their ID, name, email, and creation date in a formatted table.

Alternatively, you can use SQLite directly:
```bash
sqlite3 backend/kitchen.db
```
Then run SQL queries:
```sql
SELECT * FROM users;
.exit
```

## Notes

- The database file (`backend/kitchen.db`) is created automatically on first run
- JWT tokens expire after 7 days
- Passwords are hashed using bcrypt (not displayed in database view)
- CORS is enabled for local development

