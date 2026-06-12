
languages = {"Python", "Java", "Python", "C++", "Java", "Go"}
print("Set with duplicates removed:")
print(languages)


web_lang = {"JavaScript", "Python", "PHP"}
print("\nSecond set:", web_lang)

print("\nUnion:", languages.union(web_lang)) 
print("Intersection:", languages.intersection(web_lang)) 
print("Difference:", languages.difference(web_lang)) 

cities = ("Delhi", "Mumbai", "Delhi", "Kolkata", "Chennai")
print("\nTuple:", cities)


print("Count of 'Delhi':", cities.count("Delhi"))
print("Index of 'Mumbai':", cities.index("Mumbai"))
print("Is 'Pune' in tuple?", "Pune" in cities)


try:
    cities[0] = "Bangalore" 
except TypeError as e:
    print("\nError while modifying tuple:")
    print(f"Message: {e}")