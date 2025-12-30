# How Flavor Fusion Works: Under the Hood

This document explains the **internal logic and workflows** of Flavor Fusion. It answers "What happens when I click X?" and "How does the system know Y?". Use this to explain the *process* during your presentation.

---

## 1. How the "AI Suggestions" Work
**The Goal**: Create a unique recipe that doesn't exist in our database.

**The Workflow**:
1.  **User Action**: You click the "Get AI Suggestions" button on the Recipes page.
2.  **Frontend Request**: The browser sends a request to the backend route `/recipes/ai-suggestions`.
3.  **Backend Logic (`ai_service.py`)**:
    *   **Step 1: Authorization**: The app checks if your `GEMINI_API_KEY` is valid.
    *   **Step 2: Prompt Engineering**: The app constructs a specific text prompt for Google Gemini:
        > "Generate 3 unique, creative recipes... Return ONLY raw JSON... Include name, description, usage..."
    *   **Step 3: The API Call**: This prompt is sent securely to Google's servers.
    *   **Step 4: JSON Parsing**: Google replies with a block of text. The app strips away any markdown (like ```json) to get clean data.
    *   **Step 5: Image Mapping**: Since Gemini generates text, not images, the app iterates through the new recipes. For each one, it maps a verified, high-quality "food" image from a safe list (Unsplash) so the card looks beautiful.
4.  **Response**: The app sends this new list of recipe objects back to the browser.
5.  **Display**: JavaScript takes this data and draws new "Recipe Cards" on the screen instantly without reloading the page.

---

## 2. How "Cook Based on Pantry" Works
**The Goal**: Recommend recipes based on ingredients the user *already has*.

**The Workflow**:
1.  **Data Gathering**:
    *   **My Pantry**: The app looks at the `pantry_items` table for the current user (e.g., [Milk, Eggs, Flour]).
    *   **All Recipes**: The app looks at the `recipes` table and their associated `ingredients`.
2.  **The Algorithm (`recommendation_engine.py`)**:
    *   The app loops through **every recipe** in the database.
    *   For each recipe, it compares the **Recipe Ingredients** vs. **User Pantry Items**.
    *   **Calculation**:
        *   Recipe needs: [Milk, Flour, Sugar]
        *   User has: [Milk, Flour]
        *   **Match**: 2 out of 3 = **66% Match Score**.
3.  **Ranking**:
    *   Recipes are sorted by this score (Highest % first).
    *   Recipes with 0% match are hidden or pushed to the bottom.
4.  **Result**: The Dashboard displays the top 3-5 matches under "Cook Based On Pantry".

---

## 3. How the "Modern Dark Theme" Works
**The Goal**: Provide a consistent, high-quality visual experience without complex CSS maintenance.

**The Mechanism**:
*   **CSS Variables**: Instead of writing `#121212` (dark gray) in 50 different places, we define it once in `modern.css` as `--bg-dark`.
*   **Usage**: All components (Cards, Navbar, Modals) use `var(--bg-dark)`.
*   **Effect**: If we ever want to change the shade of black, we change it in ONE place, and the entire app updates instantly.
*   **Glassmorphism**: We use `background: rgba(255, 255, 255, 0.05)` combined with `backdrop-filter: blur(10px)`. This creates the "frosted glass" look over the background images.

---

## 4. How Data is Saved (Database)
**The Goal**: Remember users and recipes forever.

**The Mechanism**:
*   **SQLite**: The database is a single file `flavorfusion.db`.
*   **SQLAlchemy ORM**: We don't write SQL queries like `SELECT * FROM users`.
    *   We write Python code: `User.query.filter_by(username='admin').first()`.
*   **Seed Data (`seed_data` in `app.py`)**:
    *   When the app starts, it checks: "Are there any users?"
    *   If **No**: It automatically creates the Admin, the sample User, and all the 15 Kenyan recipes. This is why you can delete the database file, restart the app, and everything "resets" perfectly.

---

## 5. Security Flow
**The Goal**: Ensure only the right people access the dashboard.

**The Workflow**:
1.  **Login**: User types email/password.
2.  **Verification**: The app takes the typed password, hashes it (scrambles it), and compares it to the scrambled password in the database.
3.  **Session**: If they match, the server gives the browser a secure "Session Cookie".
4.  **Protection**: Every time you try to visit `/dashboard`, the server checks for this cookie. If it's missing, you are kicked back to `/login`.
