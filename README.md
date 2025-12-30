# Flavor Fusion

Flavor Fusion is an intelligent recipe finder and meal-planning system.

> [!NOTE]
> For detailed architecture, database schema, and technical details, please see the [Project Documentation](PROJECT_DOCUMENTATION.md).

## Features
*   **Recipe Management**: Browse, search, and view recipes. Admins can add/edit/delete.
*   **Pantry Tracker**: Keep track of ingredients you have.
*   **Smart Recommendations**: Get recipe suggestions based on your pantry.
*   **Meal Planning**: Plan weekly meals and assign recipes to days.
*   **Shopping List**: Automatically generate shopping lists from meal plans.
*   **Analytics**: View system usage stats.

## Project Structure
```
flavorfusion/
  backend/      # Flask application logic
  frontend/     # HTML templates and static assets
  database/     # SQL schema and seed files
```

## Setup & Running

1.  **Install Requirements**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the Application**
    ```bash
    cd backend
    python app.py
    ```
    *   The application will start on `http://127.0.0.1:5000`.
    *   The database is automatically created and seeded with sample data (Ingredients, Users, Recipes) on the first run.

## Login Credentials
*   **Admin**: `admin@flavorfusion.com` / `admin123`
*   **User**: `user1@example.com` / `password`
