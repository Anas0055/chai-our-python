def pet_food_recommendation(species,age):
    species = species.lower()

    if species == "dog":
        if age < 2:
            return " Puppy Food"
        elif 2 <= age <= 7:
            return "Adult Food"
        else:
            return "Senior Food"
    elif species == "cat":
        if age < 2:
            return "Kitten Food"
        elif 2 <= age <= 5:
            return "Adult Cat Food"
        else:
            return "Senior Cat Food"
    else:
        return "Unknown species please provide 'dog' or 'cat'."
    
print(pet_food_recommendation("dog", 1))
print(pet_food_recommendation("cat", 6))
print(pet_food_recommendation("dog", 5))
print(pet_food_recommendation("bird", 1))
