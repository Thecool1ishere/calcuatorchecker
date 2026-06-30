import requests
import time
import json
import io
import requests
url = "https://www.themealdb.com/api/json/v1/1/search.php?f="
recipes = []
for char in "abcdefghijklmnopqrstuvwxyz":
    response = requests.get(url+char,timeout=5)
    data = response.json()
    meals = data.get("meals")
    if meals:
        for meal in meals:
            recipes.append({
                "name": meal["strMeal"],
                "category": meal["strCategory"],
                "origin": meal["strArea"],
                "instructions": meal["strInstructions"],
                "image": meal["strMealThumb"]
            })
    time.sleep(0.2)
    
with open("recipes.json","w",encoding="utf-8") as file:
    json.dump(recipes,file,indent=4)

# import requests
# import json
# import time
# url = "https://www.themealdb.com/api/json/v1/1/search.php?f="
# recipies = []

# for char in "abcdefghijklmnopqrstuvwxyz":
#     response = requests.get(url + char,timeout=5)
#     data = response.json()
#     meals = data.get("meals")
#     if meals:
#         for meal in meals:
#             meals.append({
#             "name": meal["strMeal"],
#             "category": meal["strCategory"],
#             "origin": meal["strArea"],
#             "instructions": meal["strInstructions"],
#             "image": meal["strMealThumb"],
#             })
#     time.sleep(0.2)

# with open("recipies.json", "w", encoding="utf-8") as file:
#     json.dump(recipies,file,indent=4)