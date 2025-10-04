

routes = [
    "North Avenue",
    "East End",
    "West Loop",
    "South Street",
    "New Town",
    "Hilltop Route",
    "Central Parkway",
    "Northridge",
    "Maple Drive",
    "River Bend"
]

print("Initial list of delivery routes:")
print(routes)


routes.append("Lakeside Boulevard")          
routes.remove("East End")                    

print("\nList after adding and removing routes:")
print(routes)


routes.sort()       
print("\nAlphabetically sorted routes:")
print(routes)

routes.reverse()    
print("\nReversed route list:")
print(routes)



count_n_routes = sum(1 for route in routes if route.startswith("N"))
print(f"\nNumber of routes starting with 'N': {count_n_routes}")


long_routes = [route for route in routes if len(route) > 10]
print("\nRoutes longer than 10 characters:")
print(long_routes)
