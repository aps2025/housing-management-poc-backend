# Housing Management API - Backend

FastAPI backend for Housing Management POC application.

## Setup

### Prerequisites
- Python 3.9+
- PostgreSQL 12+

### Installation

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create `.env` file:
```bash
cp .env.example .env
```

4. Update `.env` with your database credentials:
```
DATABASE_URL=postgresql://user:password@localhost:5432/housing_management
SECRET_KEY=your-secret-key-here
```

5. Create database:
```bash
createdb housing_management
```

### Running the Server

```bash
python main.py
```

Server runs on `http://localhost:8000`

API docs: `http://localhost:8000/docs`

## API Endpoints

### Authentication
- `POST /api/auth/login` - Login user
- `POST /api/auth/logout` - Logout user

### Users
- `GET /api/users` - Get all users
- `GET /api/users/{user_id}` - Get user by ID
- `POST /api/users` - Create user
- `PUT /api/users/{user_id}` - Update user
- `DELETE /api/users/{user_id}` - Delete user

### Societies
- `GET /api/societies` - Get all societies
- `GET /api/societies/{society_id}` - Get society by ID
- `POST /api/societies` - Create society
- `PUT /api/societies/{society_id}` - Update society
- `DELETE /api/societies/{society_id}` - Delete society

### Apartments
- `GET /api/apartments` - Get all apartments
- `GET /api/apartments/{apartment_id}` - Get apartment by ID
- `POST /api/apartments` - Create apartment
- `PUT /api/apartments/{apartment_id}` - Update apartment
- `DELETE /api/apartments/{apartment_id}` - Delete apartment

### Roles
- `GET /api/roles` - Get all roles
- `GET /api/roles/{role_id}` - Get role by ID
- `POST /api/roles` - Create role
- `PUT /api/roles/{role_id}` - Update role
- `DELETE /api/roles/{role_id}` - Delete role

### Audit Logs
- `GET /api/audit-logs` - Get all audit logs
- `GET /api/audit-logs/{log_id}` - Get audit log by ID
- `DELETE /api/audit-logs` - Clear all audit logs

## Database Models

- **User** - User accounts with roles
- **Society** - Housing societies/complexes
- **Building** - Buildings within societies
- **Apartment** - Individual apartments
- **Role** - User roles with permissions
- **Permission** - User permissions
- **AuditLog** - Action audit trail

## Deployment

### Deploy to Railway

1. Push to GitHub
2. Go to [railway.app](https://railway.app)
3. Create new project
4. Connect GitHub repository
5. Add PostgreSQL plugin
6. Deploy

### Deploy to Render

1. Push to GitHub
2. Go to [render.com](https://render.com)
3. Create new Web Service
4. Connect GitHub repository
5. Add PostgreSQL database
6. Deploy

## Environment Variables

- `DATABASE_URL` - PostgreSQL connection string
- `SECRET_KEY` - JWT secret key
- `ALGORITHM` - JWT algorithm (HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES` - Token expiration time
- `CORS_ORIGINS` - Allowed CORS origins

## Notes

- All endpoints return JSON
- Timestamps are in UTC
- Audit logs track all actions
- CORS enabled for frontend
