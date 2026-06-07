def merge_orders(web_orders, app_orders):
    i = 0
    j = 0
    result = []

    while i < len(web_orders) and j < len(app_orders):
        if web_orders[i][0] <= app_orders[j][0]:
            result.append(web_orders[i])
            i += 1
        else:
            result.append(app_orders[j])
            j += 1

    while i < len(web_orders):
        result.append(web_orders[i])
        i += 1

    while j < len(app_orders):
        result.append(app_orders[j])
        j += 1

    return result


web_orders = [
    ("10:00", "web_1"),
    ("13:00", "web_2"),
    ("18:00", "web_3")
]

app_orders = [
    ("09:00", "app_1"),
    ("12:00", "app_2"),
    ("20:00", "app_3")
]

result = merge_orders(web_orders, app_orders)

for item in result:
    print(item)
