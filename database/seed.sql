-- Seed Data

-- Users
INSERT INTO users (username, email, password_hash, role) VALUES 
('admin', 'admin@flavorfusion.com', 'scrypt:32768:8:1$W...', 'admin'),
('user1', 'user1@example.com', 'scrypt:32768:8:1$W...', 'user');

-- Ingredients
INSERT INTO ingredients (name, category, default_unit) VALUES 
('Flour', 'Baking', 'cups'),
('Sugar', 'Baking', 'cups'),
('Eggs', 'Dairy', 'count'),
('Milk', 'Dairy', 'cups'),
('Chicken Breast', 'Meat', 'lbs');

-- Recipes
INSERT INTO recipes (name, description, instructions, prep_time_minutes, cook_time_minutes, servings, image_url) VALUES 
('Pancakes', 'Fluffy breakfast pancakes', 'Mix and cook.', 10, 15, 4, 'https://images.unsplash.com/photo-1567620905732-2d1ec7ab7445'),
('Chicken Stir Fry', 'Quick dinner', 'Fry chicken.', 15, 10, 2, 'https://images.unsplash.com/photo-1603133872878-684f208fb84b');

-- Recipe Ingredients
INSERT INTO recipe_ingredients (recipe_id, ingredient_id, quantity, unit) VALUES 
(1, 1, 2, 'cups'),
(1, 2, 0.25, 'cups'),
(1, 3, 2, 'count'),
(1, 4, 1.5, 'cups'),
(2, 5, 1, 'lbs');
