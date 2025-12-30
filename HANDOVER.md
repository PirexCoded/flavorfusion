# Flavor Fusion - Handover Guide 

Hi! This guide will help you open, set up, and present the **Flavor Fusion** project on your local machine.

## 1. Prerequisites (What you need)
Before starting, ensure you have these installed on your computer:
*   **Python (3.8 or newer)**: Required to run the app. [Download Here](https://www.python.org/downloads/)
    *   *Note: During installation, check the box "Add Python to PATH".*
*   **Visual Studio Code (Recommended)**: The best editor to view and run the project. [Download Here](https://code.visualstudio.com/)

## 2. Opening the Project
1.  Receive the project folder (usually a zip file) from your friend.
2.  **Unzip** the folder to a location like your Desktop or Documents.
3.  Right-click the unzipped `flavorfusion` folder and select **Open with Code** (if available), or open VS Code and go to **File > Open Folder...** and select `flavorfusion`.

## 3. Important: API Key Setup
This project uses **Google Gemini AI** for recipe suggestions. You need an API key for this to work.
1.  In the project root folder (where `requirements.txt` is), check if there is a file named `.env`.
2.  **If it's missing**:
    *   Create a new file named `.env` (just `.env`, no name before the dot).
    *   Paste the following inside it (ask your friend for the specific key if this one doesn't work):
        ```text
        GEMINI_API_KEY=AIzaSyDEZbJaiXf0KHNzj0eVX4Xz6qcv4WRHarM
        FLASK_APP=backend/app.py
        FLASK_ENV=development
        SECRET_KEY=dev-secret-key-change-in-prod
        ```
    *   Save the file.

## 4. Setup & Running the App
Open the **Terminal** in VS Code (Terminal > New Terminal) and run these commands one by one:

**Step 1: Install Dependencies** (Only needs to be done once)
```bash
pip install -r requirements.txt
```

**Step 2: Run the Application**
```bash
cd backend
python app.py
```

**Step 3: Open in Browser**
You should see a message saying `Running on http://127.0.0.1:5000`.
*   Hold `Ctrl` and click that link, or open your web browser (Chrome/Edge) and type `http://127.0.0.1:5000`.

## 5. Project Tour (How to Present)
Here is a suggested flow for your presentation:

### A. The Landing Page & Login
*   **Show**: The modern dark-themed landing page.
*   **Login Credentials**:
    *   **Email**: `user1@example.com`
    *   **Password**: `password`
*   **Action**: Click "Get Started" or "Login" and sign in.

### B. User Dashboard (The "Hub")
*   **Highlight**: The "Recommendations For You" section. Explain that this is personalized.
*   **Highlight**: The "Cook Based On Pantry" section. Explain that looking at your pantry ingredients, the app suggests matches (e.g., if you have Maize Flour, it suggests Ugali).

### C. Recipes & AI Magic (The "Wow" Factor)
*   **Navigate**: Click **Recipes** in the top navigation.
*   **Show**: The list of authentic Kenyan recipes (Ugali, Nyama Choma) with high-quality images.
*   **AI Demo**:
    1.  Point out the **"AI Suggestions"** button (top right of the list).
    2.  **Click it!**
    3.  Wait a few seconds. The app calls Google Gemini.
    4.  **Show**: Unique, creative recipes generated on the fly (e.g., "Smoked Paprika Scallops") with images. Explain that "This didn't exist in the database 5 seconds ago; AI created it."

### D. Pantry Management
*   **Navigate**: Click **Pantry**.
*   **Action**: Add an item (e.g., "Chicken").
*   **Explain**: This updates the recommendation engine in real-time.

## 6. Cleanup
When you are done, go back to the Terminal in VS Code and press `Ctrl+C` to stop the server.

Good luck with the presentation!
