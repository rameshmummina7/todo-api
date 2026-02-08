# 📝 To-Do API

A **beginner-friendly REST API** built with **FastAPI** to manage tasks.  
Perfect for learning Python backend development and REST concepts.

---

## 🚀 Features
- ✅ Create tasks
- ✅ View all tasks
- ✅ Mark tasks as complete
- ✅ Delete tasks
- 🧰 Easy to run locally
- 📚 Beginner-friendly and well-documented

---

## 🛠 Tech Stack
- **Python 3**
- **FastAPI** – for building the API
- **Uvicorn** – ASGI server to run FastAPI
- **Pydantic** – for data validation

---

## 📂 Project Structure
todo-api/
│
├── app/
│ ├── init.py
│ ├── main.py
│ └── models.py
├── requirements.txt
├── README.md
└── .gitignore
---

## 💻 Run Locally

1. **Clone the repository**  
```bash
git clone https://github.com/rameshmummina7/todo-api.git
2. Go to the project directory
cd todo-api
3. install dependencies
pip install -r requirements.txt
4. run the server
uvicorn app.main:app --reload
5. Open the API docs in your browser
http://127.0.0.1:8000/docs
