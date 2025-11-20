def print_kwargs(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}: {value}")

print_kwargs(name="anas ", power="khan")
print_kwargs(name="anaskhan")
print_kwargs(name="anas",power="khan",enemy = "dr. sardar")