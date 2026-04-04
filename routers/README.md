# 🚀 FastAPI GitHub Integration API

A modular backend built with FastAPI that integrates with GitHub OAuth to authenticate users and perform actions like creating issues and pull requests.

---

## 📌 Features

* 🔐 GitHub OAuth Login
* 👤 Fetch authenticated GitHub user
* 🐞 Create GitHub Issues
* 🔀 Create Pull Requests
* 🧱 Modular architecture (routers, services, schemas)
* ⚡ Async support using httpx

---

## 🏗️ Project Structure

```
app/
│
├── main.py
├── core/
│   └── config.py
│
├── routers/
│   ├── auth.py
│   ├── issues.py
│   └── pulls.py
│
├── schemas/
│   ├── issue.py
│   └── pr.py
│
└── services/
    └── github.py
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```
git clone https://github.com/your-username/your-repo.git
cd your-repo
```

---

### 2️⃣ Create virtual environment

```
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

---

### 3️⃣ Install dependencies

```
pip install -r requirements.txt
```

---

### 4️⃣ Setup environment variables

Create a `.env` file in root:

```
GITHUB_CLIENT_ID=your_client_id
GITHUB_CLIENT_SECRET=your_client_secret
```

---

### 5️⃣ Run the server

```
uvicorn app.main:app --reload
```

Server will start at:

```
http://localhost:8000
```

---

## 🔐 GitHub OAuth Setup

1. Go to GitHub → Settings → Developer Settings → OAuth Apps
2. Create a new OAuth App
3. Set the callback URL:

```
http://localhost:8000/auth/github/callback
```

---

## 🔄 API Endpoints

### 🔑 Auth

| Method | Endpoint                | Description              |
| ------ | ----------------------- | ------------------------ |
| GET    | `/auth/github/login`    | Redirect to GitHub login |
| GET    | `/auth/github/callback` | Handle OAuth callback    |

---

### 🐞 Issues

| Method | Endpoint                       | Description  |
| ------ | ------------------------------ | ------------ |
| POST   | `/repos/{owner}/{repo}/issues` | Create issue |

**Headers:**

```
Authorization: Bearer <access_token>
```

**Body:**

```
{
  "title": "Bug title",
  "body": "Bug description"
}
```

---

### 🔀 Pull Requests

| Method | Endpoint                      | Description         |
| ------ | ----------------------------- | ------------------- |
| POST   | `/repos/{owner}/{repo}/pulls` | Create pull request |

**Headers:**

```
Authorization: Bearer <access_token>
```

**Body:**

```
{
  "title": "PR title",
  "head": "feature-branch",
  "base": "main",
  "body": "Optional description"
}
```

---

## 🔄 OAuth Flow

1. User hits `/auth/github/login`
2. Redirects to GitHub
3. User authorizes app
4. GitHub redirects to `/auth/github/callback`
5. Backend exchanges `code` for `access_token`
6. API can now access GitHub resources

---

## 🛠️ Tech Stack

* Python
* FastAPI
* httpx
* Pydantic
* OAuth 2.0

---

## 👨‍💻 Author

Ashutosh Goyal

---
