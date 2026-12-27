**MECHANIC SHOP-API**

A RESTful API built with Flask, SQLAlchemy, Marshmallow, and the Application Factory Pattern to manage a mechanic shop system.

This API allows you to manage:

CUSTOMERS:

MECHANICS: 

SERVICE TICKETS:

Mechanic ↔ Service Ticket assignments (Many-to-Many relationship)

Inventory ↔ Service Ticket assignments (Many-to-Many relationship)

Authenticated customer access using JWT

**TECH STACK:**

- Flask

- Flask-SQLAlchemy

- FLask-SQLAlchemy (DeclarativeBase)

- Flask-Marshmallow

- Swagger UI (API documentation and interactive testing)

- unittest (Python standard library for testing)

- Flask-JWT-Extended (JWT authentication)

- Flask-Caching (performance optimization)

- Flask-Limiter (rate limiting and abuse protection)

**Design Pattern: Application Factory Pattern** 

Setup Instructions
Clone the Repository
git clone https://github.com/your-username/mechanic-shop-api.git
cd mechanic-shop-api
Create Virtual Environment:

**Mac / Linux:**

python3 -m venv venv
source venv/bin/activate

**Windows:**

python -m venv venv
venv\Scripts\activate
Install Dependencies
pip install -r requirements.txt

If you don't have a requirements file yet:

pip install flask flask-sqlalchemy flask-marshmallow marshmallow-sqlalchemy flask-jwt-extended flask-caching flask-limiter

Then generate it:

pip freeze > requirements.txt
Configure Environment Variables

Create a .env file or configure inside config.py:

SQLALCHEMY_DATABASE_URI = "sqlite:///mechanic_shop.db"
SQLALCHEMY_TRACK_MODIFICATIONS = False

# JWT
JWT_SECRET_KEY = "your-secret-key"

# Caching (simple example)
CACHE_TYPE = "SimpleCache"
CACHE_DEFAULT_TIMEOUT = 300
Initialize the Database
flask shell
from app import create_app
from app.models import db

app = create_app()
app.app_context().push()
db.create_all()
Run the Application
flask run

OR

python run.py

Server will run at:

http://127.0.0.1:5000
**API Documentation (Swagger UI)**

Swagger UI has been integrated to provide interactive API documentation.

Access it at:

http://127.0.0.1:5000/swagger
**Authentication (JWT)**

JWT authentication is implemented for protected routes such as customer registration and login.

Tokens are generated using the encode_token function located in:

app/utils/util.py

After login, include the token in requests:

Authorization: Bearer <your_token>
Caching

Caching is implemented using Flask-Caching to improve performance on frequently accessed endpoints.

Reduces database load

Speeds up repeated requests

Configurable via config.py

**Rate Limiting**

Rate limiting is implemented using Flask-Limiter to prevent abuse and ensure API stability.

Limits repeated requests from the same client

Protects endpoints from being overwhelmed

Configurable per route or globally


**Testing**

Testing is implemented using Python’s built-in unittest module.

Tests are located in:

tests/

Run tests with:

python -m unittest discover tests
Testing the API

You can test the API using:

Swagger UI (recommended)

Postman

Thunder Client

curl

Insomnia

Example:

curl http://127.0.0.1:5000/mechanics/


***DEPLOYMENT TO PRODUCTION***

Check it out live on render:
- https://mechanic-shop-api-4qa1.onrender.com/