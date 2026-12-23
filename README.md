# TRAVO – Transport Management & Travel Platform

**TRAVO** is a transport management and travel platform designed to connect transport businesses with passengers. It allows transport owners to manage their vehicles and routes while providing passengers with a way to discover available transport services.

## About the Project

TRAVO is built using Python and FastAPI, with PostgreSQL for database management and SQLAlchemy as the ORM.

The project focuses on backend development, database relationships, authentication, and transport management.

## Features

### Business Management
- Business registration and account management.
- Business profile and logo management.
- Manage multiple vehicles under one business.

### Vehicle Management
- Add and manage vehicles.
- Store vehicle details and registration numbers.
- Manage vehicle availability.
- Support public transport and private travellers.

### Route Management
- Add starting and destination cities.
- Manage routes for different vehicles.
- Store pickup and drop-off coordinates for public transport routes.

### User Management
- User registration and login.
- Email verification.
- Authentication and protected routes.

### Passenger Features
- Search transport services by starting and destination cities.
- Discover available vehicles.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | API and web application framework |
| SQLAlchemy | Database ORM |
| PostgreSQL | Relational database |
| Alembic | Database migrations |
| Pydantic | Data validation |
| Jinja2 | HTML templating |
| HTML & CSS | Frontend interface |

## Frontend Information

The HTML/CSS frontend is adapted from external sources and customized for the TRAVO project.

The backend logic, database integration, and application functionality are developed as part of this project.

## Project Structure

```text
Bus_tickets_arrangement/
│
├── migration/
│   └── versions/
│
├── source_folder/
│   ├── Routes/
│   ├── bussiness/
│   ├── users/
│   ├── utils/
│   └── vehicle/
│
├── static/
│   └── images/
│
├── template/
│
├── main.py
├── alembic.ini
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/deep-dharmani/Travo.com.git
```

### 2. Navigate to the Project

```bash
cd Travo.com
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```powershell
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your own configuration:

```env
Db_connection=your_database_connection
SECRET_KEY=your_secret_key
ALGORITHM=your_algorithm
MAIL_USERNAME=your_email
MAIL_PASSWORD=your_email_app_password
MAIL_FROM=your_email
```

Never upload your `.env` file or expose your credentials.

### 7. Run Database Migrations

```bash
alembic upgrade head
```

### 8. Start the Application

```bash
uvicorn main:app --reload
```

Open the application:

```text
http://127.0.0.1:8000
```

## Learning Goals

This project is part of my journey in backend development. Through TRAVO, I am gaining practical experience with:

- Building applications using FastAPI.
- Designing relational database structures.
- Managing database migrations with Alembic.
- Implementing authentication and email verification.
- Developing relationships between businesses, vehicles, and routes.
- Integrating backend functionality with HTML templates.

## Future Improvements

- Passenger ticket booking.
- Seat selection.
- Online payment integration.
- Interactive route maps.
- Travel history.
- Deployment for public access.

## Developer

**Deep Dharmani**

Python Backend Development | FastAPI | PostgreSQL

GitHub: [deep-dharmani](https://github.com/deep-dharmani)

LinkedIn: [Connect with me](https://www.linkedin.com/in/deep-dharmani/)

---

*TRAVO – Safe Travel with Safe Service.*
