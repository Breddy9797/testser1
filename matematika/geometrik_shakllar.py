products= {
"non":3000,
"sut":12000,
"pishloq":25000,
"tuxum":8000,
"yog":18000
}

# cities= ["tashkent","London","paris","Berlin","madrid","Rome"]
# yangi=[]
# def katta(shahar):
#     for city in shahar:
#         if city.istitle():
#             yangi.append(city)
#     return yangi
# print(katta(cities))
#
# cart= {
# "olma":5000,
# "banan":7000,
# "anor":12000,
# "uzum":8000
# }
#
# def umumiy(dict):
#     yangi=0
#     for key, values in dict.items():
#         yangi+=values
#     return yangi
# print(umumiy(cart))
# print(umumiy(products))
# #

def juft_sonlar(n):
    new_dict={}
    for i in range(1,n+1):
        if i%2==0:
            new_dict[i]=i**2
    return new_dict

print(juft_sonlar(10))
print(juft_sonlar(100))
print(juft_sonlar(1000))
print(juft_sonlar(10000))













#1 dan n gacha bolgan sonlarni 3 ga karralisini yangi listga joylaydigan funkisya yozing