# Flavor Fusion - Detailed Project Notes

This document provides a deep dive into every component of **Flavor Fusion**, outlining specific features and the underlying technologies used to build them. Use this for your presentation or technical review.

---

## 1. Frontend (The User Interface)
**Overview**: The visual layer where users interact with the app. It features a custom "Modern Dark Theme" designed for a premium, sleek aesthetic.

### Features
*   **Modern Dark Mode**: A unified dark color palette (using deep grays and vivid accents) that is easy on the eyes.
*   **Glassmorphism**: Translucent, frosted-glass effects on cards and navigation bars (`properties: backdrop-filter: blur`).
*   **Responsive Design**: Works perfectly on mobile phones, tablets, and desktops.
*   **Dynamic Interactions**: Smooth transitions, hover effects, and instant feedback (e.g., loading spinners for AI).

### Technologies Used
*   **HTML5**: Semantic structure of the pages.
*   **CSS3 (Custom)**: `modern.css` uses **CSS Variables** (`--bg-dark`, `--primary-color`) for consistent theming and easy maintenance.
*   **Bootstrap 5**: A responsive framework used for the grid system (rows/columns) and utility classes (spacing, flexbox).
*   **Jinja2**: A templating engine that injects Python data (like recipe names) into HTML before sending it to the browser.
*   **Font Awesome**: Provides the icons (e.g., the robot icon for AI, utensils for recipes).
*   **Google Fonts**: Uses the 'Inter' font family for modern, clean typography.

---

## 2. Backend (The Brain)
**Overview**: The server-side logic that handles data, security, and intelligence.

### Features
*   **MVC Architecture**: Application logic is separated into **M**odels (Database), **V**iews (Templates), and **C**ontrollers (Routes/Blueprints).
*   **Modular Structure**: The app is split into "Blueprints" (`auth`, `recipes`, `pantry`) so code is organized and scalable.

### Technologies Used
*   **Python 3**: The core programming language.
*   **Flask**: A lightweight web framework that handles URL routing (e.g., `/recipes`) and requests.
*   **Flask-SQLAlchemy**: An Object-Relational Mapper (ORM) that lets us talk to the database using Python classes instead of raw SQL code.
*   **SQLite**: A lightweight, file-based relational database used for storage during development.

---

## 3. Artificial Intelligence (AI) Features
**Overview**: The cutting-edge features that differentiate Flavor Fusion from a standard recipe app.

### Part A: Generative AI (The "Creative" Side)
*   **Feature**: **"AI Suggestions"**. When a user clicks this, the app invents new, unique recipes on the fly that don't satisfy existing database constraints.
*   **Technology**:
    *   **Google Gemini API (`gemini-flash-latest`)**: A Large Language Model (LLM) that generates recipe text (ingredients, steps) in real-time.
    *   **`google-generativeai` Library**: The Python client used to communicate with Google's servers.
    *   **Prompt Engineering**: We send specific instructions to Gemini to get JSON-formatted data back.

### Part B: Recommendation Engine (The "Logical" Side)
*   **Feature**: **"Cook Based On Pantry"**. Suggests existing recipes based on what ingredients the user actually has.
*   **Technology**:
    *   **Python Set Theory**: Uses mathematical set logic (intersection) to calculate overlap between "My Pantry" ingredients and "Recipe" ingredients.
    *   **Ranking Algorithm**: Sorts recipes by "match percentage" (e.g., "You have 90% of the ingredients for Ugali").

---

## 4. Recipe Management
**Overview**: The core content system.

### Features
*   **Catalog**: Browse a rich database of Kenyan and international recipes.
*   **Search**: Find recipes by name or ingredient.
*   **Visuals**: high-quality images for every dish.
*   **Details**: View prep time, cook time, servings, and instructions.

### Technologies Used
*   **Unsplash Source API & Wikimedia Commons**: Used to provide authentic, high-quality images for static and dynamic recipes.
*   **Flask Blueprints**: The `recipes` blueprint handles all routing logic for `/recipes` endpoints.

---

## 5. Pantry & Meal Planning
**Overview**: Tools to help users manage their kitchen.

### Features
*   **Digital Pantry**: Add/Remove ingredients from a virtual inventory.
*   **Meal Calendar**: Assign specific recipes to dates (Breakfast, Lunch, Dinner).
*   **Shopping List (logic available)**: Logic exists to calculate what ingredients are missing for a meal plan.

### Technologies Used
*   **Database Relationships**:
    *   **Many-to-Many**: A Recipe can have many Ingredients; A Meal Plan can have many Recipes.
    *   **Foreign Keys**: Linking data tables efficiently.

---

## 6. Authentication & Security
**Overview**: Keeps user data safe and personalized.

### Features
*   **Secure Login/Register**: Users create personal accounts.
*   **Session Management**: The app "remembers" you are logged in as you browse.
*   **Role-Based Access**: 'Admins' can do things 'Users' cannot (like editing global recipes).

### Technologies Used
*   **Flask-Login**: Manages user sessions and cookies.
*   **Werkzeug Security**: Hashes passwords (turns `password123` into scrambled code) so they are never stored as plain text.

---

## Summary of Tech Stack
| Layer | Technology |
| :--- | :--- |
| **Frontend** | HTML5, Modern CSS, Bootstrap 5, Jinja2 |
| **Backend** | Python 3, Flask |
| **Database** | SQLite, SQLAlchemy |
| **AI/ML** | Google Gemini API, Custom Logic |
| **Security** | Flask-Login, Werkzeug |
