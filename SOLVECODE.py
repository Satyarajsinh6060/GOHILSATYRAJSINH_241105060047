print("Book Store")

books = ["AI", "Python", "ML"]
price = [300, 400, 500]

book = input("Enter book: ")
qty = int(input("Enter quantity: "))

if book in books:
    index = books.index(book)
    total = price[index] * qty

    if total > 1000:
        discount = total * 0.1
    else:
        discount = 0

    final_total = total - discount

    print("Book:", book)
    print("Total:", total)
    print("Discount:", discount)
    print("Final Amount:", final_total)

    for i in range(3):
        print("Purchased")

    print("End")
else:
    print("Book not available")