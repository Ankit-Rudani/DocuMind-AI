"""
DocuMindAI setup and verification utility.
"""

import os
import subprocess
import sys


def check_python_version():
    if sys.version_info < (3, 8):
        print("Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        sys.exit(1)
    print(f"Python version: {sys.version}")


def install_requirements():
    print("Installing Python requirements...")
    try:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"]
        )
        print("Requirements installed successfully")
    except subprocess.CalledProcessError:
        print("Failed to install requirements")
        sys.exit(1)


def create_env_file():
    if os.path.exists(".env"):
        print(".env file already exists")
        return

    print("Creating .env file...")
    if os.path.exists(".env.example"):
        with open(".env.example", "r", encoding="utf-8") as source:
            content = source.read()
    else:
        content = """# MongoDB Configuration
MONGODB_URI=mongodb://localhost:27017/documindai

# Google Gemini API
GOOGLE_API_KEY=

# Hugging Face API Token
HUGGINGFACE_API_KEY=
HUGGINGFACEHUB_API_TOKEN=

# Cloudinary Configuration
CLOUDINARY_CLOUD_NAME=
CLOUDINARY_API_KEY=
CLOUDINARY_API_SECRET=

# JWT Secret
JWT_SECRET=

# Pinecone API variables
PINECONE_API_KEY=
PINECONE_INDEX_NAME=documindai

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
FLASK_SECRET_KEY=

# SMTP Configuration
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=
SMTP_PASSWORD=
SMTP_SENDER=
"""

    with open(".env", "w", encoding="utf-8") as target:
        target.write(content)
    print(".env file created. Update it with your actual credentials.")


def download_nltk_data():
    print("Downloading NLTK data...")
    try:
        import nltk

        nltk.download("punkt", quiet=True)
        nltk.download("stopwords", quiet=True)
        print("NLTK data downloaded")
    except Exception as e:
        print(f"Failed to download NLTK data: {e}")


def check_services():
    print("\nChecking service configurations...")
    from dotenv import load_dotenv

    load_dotenv()
    services_status = {
        "MongoDB": bool(os.getenv("MONGODB_URI")),
        "Google Gemini": bool(os.getenv("GOOGLE_API_KEY")),
        "Cloudinary": bool(os.getenv("CLOUDINARY_CLOUD_NAME")),
        "JWT Secret": bool(os.getenv("JWT_SECRET")),
        "Pinecone": bool(os.getenv("PINECONE_API_KEY")),
        "SMTP": bool(os.getenv("SMTP_SERVER") and os.getenv("SMTP_USERNAME")),
    }

    for service, configured in services_status.items():
        status = "OK" if configured else "Missing"
        print(f"{service}: {status}")

    missing = [
        service for service, configured in services_status.items() if not configured
    ]
    if missing:
        print("\nPlease configure these services in .env:")
        for service in missing:
            print(f" - {service}")
        return False
    return True


def create_project_structure():
    for directory in ["storage", "storage/pdfs", "storage/audio", "logs"]:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"Created directory: {directory}")


def test_imports():
    print("\nTesting package imports...")
    required_packages = [
        "flask",
        "google.generativeai",
        "pymongo",
        "cloudinary",
        "langchain",
        "jwt",
        "nltk",
    ]

    failed_imports = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"OK {package}")
        except ImportError as e:
            print(f"Missing {package}: {e}")
            failed_imports.append(package)

    if failed_imports:
        print(f"\nFailed to import: {', '.join(failed_imports)}")
        print("Run: pip install -r requirements.txt")
        return False
    return True


def print_next_steps():
    print("\nSetup completed.")
    print("1. Make sure MongoDB is running locally or update MONGODB_URI.")
    print("2. Configure SMTP credentials in .env.")
    print("3. Start the application with: python app.py")
    print("4. Open http://localhost:5000")


def main():
    print("Setting up DocuMindAI")
    print("=" * 60)
    check_python_version()
    install_requirements()
    create_env_file()
    download_nltk_data()
    create_project_structure()
    if not test_imports():
        sys.exit(1)
    services_configured = check_services()
    print_next_steps()
    if not services_configured:
        print("\nWarning: some services are not configured yet.")


if __name__ == "__main__":
    main()
