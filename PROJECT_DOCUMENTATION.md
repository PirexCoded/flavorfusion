# Flavor Fusion - Project Documentation

## 1. Overview
Flavor Fusion is a comprehensive web application designed to help users manage recipes, track their pantry, plan meals, and generate shopping lists. It leverages a rule-based recommendation engine to suggest recipes based on available ingredients.

## 2. Architecture
The application follows a standard Model-View-Controller (MVC) pattern adapted for Flask (Blueprints).

### Backend
*   **Framework**: Python 3 with Flask.
*   **Database**: SQLAlchemy ORM with SQLite (development).
*   **AI Integration**: Google Gemini API (`google-generativeai`) for dynamic content.
*   **Structure**: Modularized using Flask Blueprints for scalability.
    *   `auth`: Authentication (Login/Register).
    *   `user`: User dashboard.
    *   `admin`: Admin dashboard using shared templates.
    *   `recipes`: Recipe browsing, management, and AI generation.
    *   `pantry`: Ingredient tracking.
    *   `meal_plans`: Calendar-based planning.
    *   `analytics`: System usage stats.

### Frontend
*   **Templating**: Jinja2 (server-side rendering).
*   **Styling**: Modern Dark Theme (`modern.css`) with Glassmorphism and Bootstrap 5.
*   **Interactivity**: Vanilla JS for dynamic elements (AI loading states, modals).

## 3. Database Schema
The database (SQLite by default) consists of the following relationship models:

*   **User**: Stores auth credentials and role (`admin` vs `user`).
*   **Recipe**: Core entity containing instructions, timing, and metadata.
*   **Ingredient**: Standardized list of ingredients (e.g., "Flour", "Eggs").
*   **RecipeIngredient**: Many-to-Many link between Recipes and Ingredients with quantity.
*   **PantryItem**: Ingredients available in a user's inventory.
*   **MealPlan**: A user's plan for a specific date range.
*   **MealPlanRecipe**: Links recipes to a MealPlan with a specific date and meal type.

## 4. Key Features & Logic

### AI Recipe Generation (Gemini)
*   **Location**: `backend/services/ai_service.py`
*   **Logic**:
    *   Connects to Google Gemini API (`gemini-flash-latest`) using `GEMINI_API_KEY`.
    *   Generates structured JSON for unique recipes based on user prompts or defaults.
    *   Falls back to mock data if the API limit is reached or key is missing.
    *   Maps generated recipes to high-quality curated images to ensure visual consistency.

### Recommendation Engine
*   **Location**: `backend/services/recommendation_engine.py`
*   **Logic**: Calculates an "overlap score" for each recipe based on the user's `PantryItem`s.
    *   `Score = (Matching Ingredients / Total Recipe Ingredients)`
    *   Recipes are sorted by this score in descending order.

### Shopping List Generator
*   **Location**: `backend/services/shopping_list_generator.py`
*   **Logic**:
    1.  Aggregates total ingredients needed for a selected `MealPlan`.
    2.  Subtracts quantities already available in the user's `PantryItem`s.
    3.  Outputs the net list of items to buy, rounded to 2 decimal places.

## 5. Project Structure
```text
flavorfusion/
├── backend/
│   ├── models/         # SQLAlchemy Database Models
│   ├── routes/         # Flask Blueprints (Controllers)
│   ├── services/       # Business Logic (AI, Recommendations, Shopping List)
│   ├── app.py          # Application Factory & Seeder
│   ├── config.py       # App Configuration
│   └── database.py     # DB Instance
├── frontend/
│   ├── static/         # CSS (Modern Theme), JS, Images
│   └── templates/      # Jinja2 HTML Templates
├── database/           # DB artifacts
├── .env                # Environment Variables (API Keys)
└── requirements.txt    # Python dependencies
```

## 6. Setup & Installation

### Prerequisites
*   Python 3.8+
*   pip

### Installation Steps
1.  **Clone/Download** the repository.
2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Configuration**:
    *   Create a `.env` file in the root directory.
    *   Add your API key: `GEMINI_API_KEY=your_key_here`.
4.  **Run Application**:
    ```bash
    cd backend
    python app.py
    ```
    *   The database is automatically created and seeded with sample data (Admin/User accounts, sample recipes) on the first run.
5.  **Access**: Open `http://127.0.0.1:5000` in your browser.

## 7. Troubleshooting
*   **Import Errors**: Ensure you run `python app.py` from the `backend` directory, or ensure your `PYTHONPATH` includes the project root.
*   **Database Issues**: Delete `flavorfusion.db` (usually in `backend/instance` or root) to trigger a fresh re-seed.
*   **AI Issues**: Verify your `GEMINI_API_KEY` is correct in `.env`. Check console for quota limit errors.
