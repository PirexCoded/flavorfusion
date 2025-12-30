import os
import json
import random
import google.generativeai as genai
from backend.config import Config

class AIService:
    def __init__(self):
        self.api_key = Config.GEMINI_API_KEY
        if self.api_key:
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel('gemini-flash-latest')
        else:
            print("Warning: GEMINI_API_KEY not found. Using mock data.")
            self.model = None

        self.mock_recipes = [
             {
                "name": "Spicy Thai Basil Chicken",
                "description": "A classic Thai street food dish with fresh basil and chili.",
                "image_url": "https://images.unsplash.com/photo-1589302168068-964664d93dc0?auto=format&fit=crop&w=800&q=80",
                "prep_time": 15,
                "cook_time": 10
            },
            {
                "name": "Mushroom Risotto",
                "description": "Creamy Italian rice dish with wild mushrooms and parmesan.",
                "image_url": "https://images.unsplash.com/photo-1476124369491-e7addf5db371?auto=format&fit=crop&w=800&q=80",
                "prep_time": 20,
                "cook_time": 40
            },
            {
                "name": "Avocado Toast with Poached Egg",
                "description": "Healthy breakfast with creamy avocado and perfectly poached egg.",
                "image_url": "https://images.unsplash.com/photo-1525351484163-7529414395d8?auto=format&fit=crop&w=800&q=80",
                "prep_time": 10,
                "cook_time": 5
            }
        ]

    def get_suggestions(self, count=3):
        """Fetch recipe suggestions from Gemini API or fallback to mock data."""
        if not self.model:
            return random.sample(self.mock_recipes, min(count, len(self.mock_recipes)))

        try:
            prompt = f"""
            Generate {count} unique, creative, and delicious recipe ideas.
            Return ONLY a raw JSON array (no markdown formatting).
            Each object in the array must have these keys:
            - "name": string (Recipe Name)
            - "description": string (Short description, max 15 words)
            - "prep_time": integer (in minutes)
            - "cook_time": integer (in minutes)
            - "image_keyword": string (A single main ingredient or dish name to search for an image, e.g. "pasta", "chicken", "salad")
            """
            
            response = self.model.generate_content(prompt)
            
            # Clean up potential markdown formatting from the response
            text = response.text.replace('```json', '').replace('```', '').strip()
            
            recipes = json.loads(text)
            
            # Map recipes to reliable Unsplash images
            # Since dynamic search URLs can be unreliable, we use a curated list of high-quality food images
            safe_images = [
                "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?auto=format&fit=crop&w=800&q=80", # Salad
                "https://images.unsplash.com/photo-1567620905732-2d1ec7ab7445?auto=format&fit=crop&w=800&q=80", # Pancakes
                "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?auto=format&fit=crop&w=800&q=80", # Pizza
                "https://images.unsplash.com/photo-1482049016688-2d3e1b311543?auto=format&fit=crop&w=800&q=80", # Toast
                "https://images.unsplash.com/photo-1484723091739-30a097e8f929?auto=format&fit=crop&w=800&q=80", # French Toast
                "https://images.unsplash.com/photo-1540189549336-e6e99c3679fe?auto=format&fit=crop&w=800&q=80", # Salad 2
                "https://images.unsplash.com/photo-1504674900247-0877df9cc836?auto=format&fit=crop&w=800&q=80", # Meat
                "https://images.unsplash.com/photo-1473093295043-cdd812d0e601?auto=format&fit=crop&w=800&q=80", # Pasta
                "https://images.unsplash.com/photo-1555939594-58d7cb561ad1?auto=format&fit=crop&w=800&q=80", # BBQ
                "https://images.unsplash.com/photo-1565557623262-b51c2513a641?auto=format&fit=crop&w=800&q=80", # Curry
            ]
            
            for recipe in recipes:
                # Assign a random high-quality image to ensure visual appeal
                recipe['image_url'] = random.choice(safe_images)

            return recipes

            return recipes

        except Exception as e:
            print(f"Error fetching from Gemini: {e}")
            return random.sample(self.mock_recipes, min(count, len(self.mock_recipes)))
