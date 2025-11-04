# Flask MongoDB Users API

A simple Flask REST API for managing users with MongoDB Atlas.

## Features

- Add users to MongoDB
- Retrieve all users from MongoDB
- Input validation
- Environment variable configuration

## Prerequisites

- Python 3.7+
- MongoDB Atlas account
- macOS, Linux, or Windows

## Setup Instructions

### 1. Clone or Download the Project

```bash
cd flask-mongo
```

### 2. Create Virtual Environment

```bash
# Create virtual environment
python3 -m venv .venv

# Activate it (macOS/Linux)
source .venv/bin/activate


# On Windows use:
# .venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

**Required packages:**
- `Flask>=3.0.0` - Web framework
- `pymongo>=4.6.0` - MongoDB driver
- `python-dotenv>=1.0.1` - Environment variable management
- `flask-cors>=4.0.0` - Cross-origin resource sharing

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add your MongoDB connection string:

```properties
MONGO_URI="mongodb+srv://username:password@cluster0.xxxxx.mongodb.net/?appName=Cluster0"
DB_NAME=users_demo
PORT=5001
```

**Important:** 
- Replace `username` and `password` with your MongoDB Atlas credentials
- Replace `cluster0.xxxxx` with your actual cluster address
- Don't commit `.env` to version control (already in `.gitignore`)

### 5. Run the Application

```bash
python3 app.py
```

You should see:
```
 * Running on http://127.0.0.1:5001
 * Running on all addresses (0.0.0.0)
```

## API Endpoints

### Get All Users

**Request:**
```bash
curl http://localhost:5001/get-users
```

**Response:**
```json
[
  {
    "id": "507f1f77bcf86cd799439011",
    "name": "Ada Lovelace",
    "email": "ada@demo.com",
    "age": 28
  }
]
```

### Add a User

**Request:**
```bash
curl -X POST http://localhost:5001/add-user \
  -H "Content-Type: application/json" \
  -d '{"name":"Ada Lovelace","email":"ada@demo.com","age":28}'
```

**Response:**
```json
{
  "id": "507f1f77bcf86cd799439011",
  "name": "Ada Lovelace",
  "email": "ada@demo.com",
  "age": 28
}
```

**Validation Rules:**
- `name` - required, non-empty string
- `email` - required, non-empty string
- `age` - required, must be an integer

**Error Response (400):**
```json
{
  "error": "name, email, and age are required"
}
```

## MongoDB Atlas Setup

1. Go to [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. Create a free cluster
3. Database Access → Add Database User
4. Network Access → Add IP Address (your IP or `0.0.0.0/0` for testing)
5. Connect → Drivers → Copy connection string
6. Paste into `.env` file's `MONGO_URI`


## Deactivating Virtual Environment

When done, deactivate the virtual environment:

```bash
deactivate
```

## License

MIT