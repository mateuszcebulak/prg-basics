countries = [
{"name":"Poland", "population":38000000},
{"name":"England", "population":40000009009},
{"name":"Germany", "population":5000}

]
for i in countries:
    for key,value in i.items():
        print(f"{key} : {value}")