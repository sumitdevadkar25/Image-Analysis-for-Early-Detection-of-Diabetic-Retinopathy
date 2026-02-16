# ---------------- BASIC SETUP ----------------
import os
# Must be set before importing tensorflow
os.environ["TF_USE_LEGACY_KERAS"] = "1"
import sqlite3
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"
os.environ["CUDA_VISIBLE_DEVICES"] = "-1"

from flask import Flask, render_template, request, redirect, session, url_for
from tensorflow.keras.models import load_model
from PIL import Image
import numpy as np

# ---------------- APP INIT ----------------
app = Flask(__name__)
app.secret_key = "dr_secret_key"   # required for session

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ---------------- DATABASE ----------------
DB_PATH = os.path.join(BASE_DIR, "dr_users.db")

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    db = get_db()
    db.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)
    db.commit()
    db.close()

# ---------------- UPLOAD FOLDER ----------------
UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# ---------------- LOAD MODEL ----------------
MODEL_PATH = os.path.join(BASE_DIR, "dr_model.h5")
model = load_model(MODEL_PATH, compile=False)

# ---------------- CLASS LABELS ----------------
CLASSES = [
    "No Diabetic Retinopathy",
    "Mild Diabetic Retinopathy",
    "Moderate Diabetic Retinopathy",
    "Severe Diabetic Retinopathy",
    "Proliferative Diabetic Retinopathy"
]

EXPLANATIONS = {
    0: "No signs detected. Retina appears healthy.",
    1: "Early-stage diabetic retinopathy detected.",
    2: "Moderate stage detected. Blood vessel damage visible.",
    3: "Severe stage detected. Immediate medical attention advised.",
    4: "Advanced stage detected. High risk of vision loss."
}

# ---------------- ROUTES ----------------

@app.route("/")
def index():
    return redirect(url_for("login"))


# ---------- REGISTER ----------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        db = get_db()
        try:
            db.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, password)
            )
            db.commit()
            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            return render_template("register.html", error="Username already exists")
        finally:
            db.close()

    return render_template("register.html")

# ---------- LOGIN ----------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        db = get_db()
        user = db.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        ).fetchone()
        db.close()

        if user:
            session["user"] = username
            return redirect(url_for("prediction"))
        else:
            return render_template("login.html", error="Invalid username or password")

    return render_template("login.html")

# ---------- LOGOUT ----------
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

# ---------- PROTECTED PAGE ----------
@app.route("/prediction")
def prediction():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("prediction.html")

# ---------- PREDICT ----------
@app.route("/predict", methods=["POST"])
def predict():
    if "user" not in session:
        return redirect(url_for("login"))

    if "file" not in request.files:
        return render_template("prediction.html", error="No file selected")

    file = request.files["file"]
    if file.filename == "":
        return render_template("prediction.html", error="No file selected")

    file_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(file_path)

    img = Image.open(file_path).convert("RGB").resize((224, 224))
    img_array = np.expand_dims(np.array(img) / 255.0, axis=0)

    preds = model.predict(img_array)
    idx = int(np.argmax(preds))
    confidence = float(np.max(preds)) * 100

    return render_template(
        "prediction.html",
        image=file.filename,
        result=CLASSES[idx],
        confidence=f"{confidence:.2f}%",
        explanation=EXPLANATIONS[idx]
    )

# ---------------- RUN ----------------
if __name__ == "__main__":
    init_db()   # creates users table automatically
    app.run(debug=True)
