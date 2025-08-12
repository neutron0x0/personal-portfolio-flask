import os, csv
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET", "dev-secret")

# Personal info
PERSONAL = {
    "name": "BOYA UDAY KUMAR",
    "title": "Python Developer / AI Student",
    "bio": "Passionate about AI, Machine Learning, and developing impactful solutions."
}

# Projects list with internal links to detail pages
PROJECTS = [
    {
        "title": "Facial Recognition Based Attendance System",
        "description": "Automated attendance tracking system using facial recognition technology to improve efficiency and accuracy.",
        "link": "/project1"
    },
    {
        "title": "Rapid COVID-19 Diagnosis from Portable Chest X-rays via Texture-Based Classification",
        "description": "Developed a texture-based COVID-19 diagnosis model using chest X-ray images, extracting GLCM, LBP, and statistical features for accurate classification.",
        "link": "/project2"
    }
]

@app.route("/")
def index():
    return render_template("index.html", personal=PERSONAL, projects=PROJECTS)

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        subject = request.form.get("subject", "").strip()
        message = request.form.get("message", "").strip()

        if not (name and email and message):
            flash("Please fill in Name, Email and Message.", "error")
            return redirect(url_for("contact"))

        os.makedirs("data", exist_ok=True)
        with open("data/contacts.csv", "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([datetime.utcnow().isoformat(), name, email, subject, message])

        flash("Message received - thank you!", "success")
        return redirect(url_for("thanks"))

    return render_template("contact.html")

@app.route("/thanks")
def thanks():
    return render_template("thanks.html")

# New project detail pages
@app.route("/project1")
def project1():
    return render_template("project1.html", personal=PERSONAL)

@app.route("/project2")
def project2():
    return render_template("project2.html", personal=PERSONAL)

if __name__ == "__main__":
    app.run(debug=True)
