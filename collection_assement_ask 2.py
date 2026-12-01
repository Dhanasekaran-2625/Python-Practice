
products = ("computer","hard disk","camera","camera","tripod","lenses")
print("products:", products)

print("First products:",products[0])
print("last products",products[4])
print("first 3 products",products[0:3])
check_product = "tripod"
if check_product in products:
    print("product found")
else:
    print("product not found")
count = 0
for product in products:
    if product == "camera":
        count = count + 1

print("camera count:",count)
print("product_index:",products.index("hard disk"))
print("product_index:",products.index("tripod"))

products = ("computer","hard disk","camera","camera","tripod","lenses")
product_to_list = list(products)
print("product to list:",product_to_list)
new_list = ["bike" , "cash"]
product_to_list.extend(new_list)
print(product_to_list)

