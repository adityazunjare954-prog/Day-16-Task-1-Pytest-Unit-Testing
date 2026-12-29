from src.catalogue import ProductCatalogue


def main():
    catalogue = ProductCatalogue()

    print("=" * 45)
    print("       E-COMMERCE PRODUCT CATALOGUE")
    print("=" * 45)

    while True:
        print("\n1. Add Product")
        print("2. View All Products")
        print("3. Search Product")
        print("4. Delete Product")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        try:
            if choice == "1":
                product = {
                    "id": int(input("Product ID: ")),
                    "name": input("Product Name: "),
                    "price": float(input("Price: ")),
                    "category": input("Category: "),
                    "stock": int(input("Stock: "))
                }

                catalogue.add_product(product)
                print("Product added successfully!")

            elif choice == "2":
                products = catalogue.list_products()

                if not products:
                    print("No products available.")
                else:
                    for product in products:
                        print(product)

            elif choice == "3":
                keyword = input("Enter product name/category: ")
                results = catalogue.search_products(keyword)

                if results:
                    for product in results:
                        print(product)
                else:
                    print("No matching products found.")

            elif choice == "4":
                product_id = int(input("Enter product ID: "))
                catalogue.delete_product(product_id)
                print("Product deleted successfully!")

            elif choice == "5":
                print("Thank you for using the catalogue!")
                break

            else:
                print("Invalid choice. Try again.")

        except (ValueError, Exception) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()