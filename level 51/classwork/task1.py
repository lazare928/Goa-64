products = {
    "ვაშლი": 50,
    "მსხალი": 80,
    "კივი": 120,
    "ბანანი": 70,
    "ფორთოხალი": 180,
    "საზამთრო": 90
}

products = dict(filter(lambda item: item[1] < 90, products.items()))


