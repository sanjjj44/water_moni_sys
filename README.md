# Water Monitor Project

## Overview
This project is a **Water Quality Monitoring System** designed for Tamil Nadu, India. It allows Users and Admins to monitor real-time water quality metrics (pH, Turbidity, Temperature) for various rivers, lakes, and dams. It includes features for data visualization, user reporting, and feedback.

## Technology Stack

### Frontend
-   **HTML5 & CSS3**: Custom responsive design with specific aesthetics (Glassmorphism, Dark/Light themes).
-   **JavaScript (Vanilla)**: logical handling, API integration, and DOM manipulation.
-   **Bootstrap 5**: Layout framework and responsive utilities.
-   **Leaflet.js**: Interactive maps using OpenStreetMap tiles.
-   **Chart.js**: Real-time data visualization charts.

### Backend
-   **Python**: Core programming language.
-   **FastAPI**: Modern, fast web framework for building the REST API.
-   **Pydantic**: Data validation and strict schema definition.
-   **Uvicorn**: ASGI web server implementation.

### Database / Cloud
-   **Firebase Firestore (Ready)**: The codebase includes hooks (`firebase-admin`) to connect to Google Firestore for real data persistence.
-   **In-Memory Mock Database**: Currently running in a "Mock Mode" for development/demonstration without needing API keys.

## Features
1.  **Role-Based Access**:
    -   **User**: Can view map, checked live stats, submit pollution reports, and give app feedback.
    -   **Admin**: Can view all submitted reports and feedback statistics.
2.  **Interactive Map**: Displays water bodies across Tamil Nadu (Chennai, Trichy, Madurai, etc. added).
3.  **Live Analytics**: Simulates real-time changes in pH and Turbidity levels.
4.  **Reporting System**: Users can geotag and report pollution incidents (e.g., sewage, plastic waste).

## How to Run
1.  **Backend**:
    ```bash
    pip install -r backend/requirements.txt
    python -m uvicorn backend.main:app --reload
    ```
2.  **Frontend**: Open `index.html` (or separate login pages `user-login.html`, `admin-login.html`) in your browser.
