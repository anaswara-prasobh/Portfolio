from flask import Flask, render_template, request, redirect, url_for, flash
from slugify import slugify

app = Flask(__name__)
app.secret_key = "change_this_to_a_random_secret"

# --------------------------------------------------
# Personalization: change these values to customize
# - Update `PERSONAL_INFO` name, title, bio, and socials
# - Update `PROJECTS` list with your projects (title, description, tags, url)
# Each project will generate a URL-safe `slug` automatically.
# --------------------------------------------------
PERSONAL_INFO = {
    "name": "Anaswara Prasobh",
    "title": "Aspiring Software Developer",
    "bio": "MCA student with a strong foundation in programming and web development. I build full-stack applications using Python, Flask, Django, and modern web technologies, with a focus on clean code and practical problem-solving.",
    "email": "prasobhanaswara@gmail.com",
    "location": "Ernakulam, Kerala, India",
    "socials": [
        {"name": "GitHub", "url": "https://github.com/anaswara-prasobh"},
        {"name": "LinkedIn", "url": "https://linkedin.com/in/anaswara-prasobh-22b52b394"},
    ]
}

PROJECTS = [
    {
        "title": "Candle Store Mangement System",
        "description": "A sleek, user-friendly E-commerce site built with Flask. Online Home Fragrance and Candle Store, is created to simplify transactions between the customer that wants to buy incense sticks or candles from a single store that offers large verity. It is created to minimize manual storage of data. The project aims to give customers a large E-commerse site for home fragrance selections with delivery details shown. It can also show delivery to a customer’s address after the order’s been placed. ",
        "tags": ["Flask", "HTML", "CSS", "JavaScript","MySQL"],
        "image": "/static/images/Fragrance.png",
    },
    {
        "title": "Curtain Store Management System",
        "description": "A use-friendly web application for managing curtain store operations, built with PHP and MySQL. Online Home Fragrance and Candle Store, is created to as a highly user-friendly interface between the customer that wants to buy incense sticks or candles and the store that sells them. The project aims to help customers order custom sized curtains. The project aims to help customers order custom sized curtains.",
        "tags": ["PHP","HTML", "CSS", "JavaScript","MySQL"],
        "image": "/static/images/Curtain.png",
    },
    {
    "title": "AI Chatbot",
    "description": "A lightweight AI-powered chatbot built using the Bottle web framework and Groq’s LLM API. The application allows users to interact with an AI assistant through a simple web interface. User messages are sent to the Groq API using secure API keys, and responses are generated in real time. The project demonstrates REST API integration, prompt handling, backend–frontend communication, and basic conversational AI concepts using a minimal Python framework.",
    "tags": ["Python", "Bottle", "Groq API", "HTML", "CSS", "JavaScript"],
    "image": "/static/images/AI.png"
    }

]

for p in PROJECTS:
    p.setdefault("slug", slugify(p["title"]))


@app.route("/")
def home():
    return render_template("index.html", personal=PERSONAL_INFO, projects=PROJECTS)


@app.route("/project/<slug>")
def project_detail(slug):
    project = next((p for p in PROJECTS if p.get("slug") == slug), None)
    if not project:
        return redirect(url_for("home"))
    return render_template("project.html", project=project, personal=PERSONAL_INFO)


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        message = request.form.get("message")
        # Personalize: replace this with real email sending or a backend service
        print(f"Contact form submitted: {name} <{email}>: {message}")
        flash("Thanks for your message — I'll get back to you soon.")
        return redirect(url_for("contact"))
    return render_template("contact.html", personal=PERSONAL_INFO)


if __name__ == "__main__":
    app.run(debug=True)
