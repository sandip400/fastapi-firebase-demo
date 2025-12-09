from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import db

app = FastAPI(title="Simple User Info Form")

# Mount static files (CSS, JS, images)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Templates folder
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def show_form(request: Request):
    """
    Display a simple form to take basic user information.
    """
    return templates.TemplateResponse("form.html", {"request": request})


@app.post("/submit", response_class=HTMLResponse)
async def submit_form(
    request: Request,
    name: str = Form(...),
    email: str = Form(...),
    age: int = Form(...),
    city: str = Form(...),
):
    """
    Handle form submission and show the data back to the user.
    Saves data to Firebase Firestore.
    """
    user_data = {
        "name": name,
        "email": email,
        "age": age,
        "city": city,
    }
    
    # Save to Firestore
    db.add_user(user_data)
    
    return templates.TemplateResponse(
        "result.html",
        {
            "request": request,
            "user": user_data,
        },
    )

@app.get("/users", response_class=HTMLResponse)
async def list_users(request: Request):
    """
    Fetch all users from Firestore and display them.
    """
    users = db.get_all_users()
    return templates.TemplateResponse("users.html", {"request": request, "users": users})
