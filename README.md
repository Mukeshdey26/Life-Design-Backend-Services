Life Design Backend Service

A Python-based microservice built with FastAPI that tracks user growth activities (Health, Learning) and provides optimization insights. This project follows a modular "Service-Repository" architecture to ensure scalability and clean separation of concerns.

🚀 Setup & Installation

1. Prerequisites
 Python 3.8 or higher

 pip (Python package manager)

3. Installation
   Navigate to the project directory and install the required dependencies:

# (Optional) Create a virtual environment
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

3. Running the Server
   Start the application using Uvicorn:

   python main.py

You should see output indicating the server is running at http://127.0.0.1:8000

📖 API Usage & Testing
 You can interact with the API via the Interactive Documentation (Swagger UI) or using cURL commands.

Option 1: Interactive Documentation (Recommended)
Open your browser and navigate to: 👉 http://127.0.0.1:8000/docs

Option 2: cURL Commands
You can use the following commands in your terminal to test the endpoints.

1. Log an Activity (POST)
Logs 120 minutes of "Learning" for user goal_1.

curl -X POST "http://127.0.0.1:8000/activities" \
-H "Content-Type: application/json" \
-d '{
  "goal_id": "goal_1",
  "activity_type": "Learning",
  "value": 120,
  "timestamp": "2026-01-13T10:00:00"
}'

2. Get Dashboard Summary (GET)
Retrieves all activities logged for goal_1.

curl -X GET "http://127.0.0.1:8000/dashboard/goal_1"

3. Get Optimization Insights (GET)
Returns the Consistency Score, Wellness Warnings, and Recommendations.

curl -X GET "http://127.0.0.1:8000/insights/optimization"


🏗️ Project Structure
The project is organized into modular layers to simulate a production-grade environment:

life_design_backend/
├── app/
│   ├── api.py           # API Routes (Endpoints)
│   ├── models.py        # Pydantic Data Models
│   ├── services.py      # Business Logic (Calculations, Insights)
│   └── repositories.py  # Data Access Layer (In-memory storage)
├── main.py              # Application Entry Point
├── requirements.txt     # Project Dependencies
└── README.md            # Documentation

