# Diabetic Retinopathy Prediction

A Flask-based web application for detecting and classifying the severity of Diabetic Retinopathy (DR) from retinal fundus images using a pre-trained Deep Learning model.

## 🚀 Features

*   **User System**: Secure registration and login mechanism.
*   **Image Upload**: Simple interface for uploading retinal scans.
*   **Automated Analysis**: Instant prediction of DR stage using AI.
*   ** Detailed Results**:
    *   Classification (No DR to Proliferative DR)
    *   Confidence Score (%)
    *   Medical Explanation for the predicted stage.

## 🛠️ Prerequisites

*   Python 3.10+
*   TensorFlow
*   Flask

## 📦 Installation & Setup

1.  **Clone the Repository**
    ```bash
    git clone <repository-url>
    cd Diabetic_Retention_Project
    ```

2.  **Set Up Virtual Environment**
    It is recommended to use a virtual environment to manage dependencies.

    **Windows:**
    ```bash
    python -m venv app/dr_env
    .\app\dr_env\Scripts\activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```
    *Note: `tf_keras` is required for legacy Keras 2 model compatibility with newer TensorFlow versions.*

## 🏃‍♂️ How to Run

1.  **Activate the Environment** (if not already active)
    ```bash
    .\app\dr_env\Scripts\activate
    ```

2.  **Start the Application**
    From the project root directory:
    ```bash
    python -m app.app
    # OR
    python app/app.py
    ```

3.  **Access the Web Interface**
    Open your web browser and navigate to:
    [http://127.0.0.1:5000](http://127.0.0.1:5000)

## 📂 Project Structure

```
Diabetic_Retention_Project/
├── app/
│   ├── app.py              # Main Flask application logic
│   ├── dr_model.h5         # Pre-trained Keras model
│   ├── dr_users.db         # SQLite database for users
│   ├── static/             # CSS, images, and upload folder
│   └── templates/          # HTML templates (Login, Register, Predict)
├── notebooks/              # Jupyter notebooks for model training/analysis
├── requirements.txt        # Project dependencies
└── README.md               # Project documentation
```

## ⚠️ Important Notes

*   **Model Compatibility**: The application automatically handles legacy Keras model loading by setting `TF_USE_LEGACY_KERAS=1` internally in `app.py`. Ensure `tf_keras` is installed.
*   **Database**: The `users` table is automatically created in `dr_users.db` on first run if it doesn't exist.

## 🤝 Contributing

Contributions are welcome! Please fork the repository and submit a pull request.
