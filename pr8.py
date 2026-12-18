import numpy as np


class DataAnalytics:

    def __init__(self):
        self.__array = None

    @classmethod
    def welcome(cls):
        print(" WELCOME TO NUMPY ANALYZER")

    @staticmethod
    def display_message(message):
        print("\n" + message)

    def __check_array(self):
        if self.__array is None:
            print("Please create an array first!")
            return False
        return True

    def create_array(self):
        print("\n Create a NumPy Array")
        print("1. 1D Array")
        print("2. 2D Array")
        print("3. 3D Array")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                n = int(input("Enter number of elements: "))
                if n <= 0:
                    print("Size must be positive.")
                    return

                values = list(map(int, input(
                    f"Enter {n} elements separated by space: "
                ).split()))

                if len(values) != n:
                    print("Please enter exactly", n, "elements.")
                    return

                self.__array = np.array(values)

            elif choice == "2":
                rows = int(input("Enter number of rows: "))
                cols = int(input("Enter number of columns: "))

                if rows <= 0 or cols <= 0:
                    print("Dimensions must be positive.")
                    return

                total = rows * cols
                values = list(map(int, input(
                    f"Enter {total} elements separated by space: "
                ).split()))

                if len(values) != total:
                    print("Incorrect number of elements.")
                    return

                self.__array = np.array(values).reshape(rows, cols)

            elif choice == "3":
                layers = int(input("Enter number of layers: "))
                rows = int(input("Enter number of rows: "))
                cols = int(input("Enter number of columns: "))

                if layers <= 0 or rows <= 0 or cols <= 0:
                    print("Dimensions must be positive.")
                    return

                total = layers * rows * cols
                values = list(map(int, input(
                    f"Enter {total} elements separated by space: "
                ).split()))

                if len(values) != total:
                    print("Incorrect number of elements.")
                    return

                self.__array = np.array(values).reshape(
                    layers, rows, cols
                )

            else:
                print("Invalid choice!")
                return

            print("\nArray created successfully!")
            print(self.__array)
            print("Array dimensions:", self.__array.ndim)
            print("Array shape:", self.__array.shape)

        except ValueError:
            print("Please enter valid numbers.")

    def indexing_slicing(self):
        if not self.__check_array():
            return

        print("\n Indexing and Slicing ")
        print("1. Indexing")
        print("2. Slicing")
        print("3. Go Back")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                if self.__array.ndim == 1:
                    index = int(input("Enter index: "))
                    print("Element:", self.__array[index])

                elif self.__array.ndim == 2:
                    row = int(input("Enter row index: "))
                    col = int(input("Enter column index: "))
                    print("Element:", self.__array[row, col])

                else:
                    layer = int(input("Enter layer index: "))
                    row = int(input("Enter row index: "))
                    col = int(input("Enter column index: "))
                    print("Element:", self.__array[layer, row, col])

            elif choice == "2":
                if self.__array.ndim == 1:
                    start = int(input("Enter start index: "))
                    end = int(input("Enter end index: "))
                    print("Sliced Array:")
                    print(self.__array[start:end])

                elif self.__array.ndim == 2:
                    r1 = int(input("Enter row range (start:end): "))
                    r2 = int(input("Enter row range end: "))
                    c1 = int(input("Enter column range start: "))
                    c2 = int(input("Enter column range end: "))

                    print("Sliced Array:")
                    print(self.__array[r1:r2, c1:c2])

                else:
                    l1 = int(input("Enter layer start: "))
                    l2 = int(input("Enter layer end: "))
                    r1 = int(input("Enter row start: "))
                    r2 = int(input("Enter row end: "))
                    c1 = int(input("Enter column start: "))
                    c2 = int(input("Enter column end: "))

                    print("Sliced Array:")
                    print(self.__array[l1:l2, r1:r2, c1:c2])

            elif choice == "3":
                return

            else:
                print("Invalid choice!")

        except (ValueError, IndexError):
            print("Invalid index or range.")

    def get_second_array(self):
        values = list(map(int, input(
            f"Enter {self.__array.size} elements separated by space: "
        ).split()))

        if len(values) != self.__array.size:
            print("Please enter the correct number of elements.")
            return None

        return np.array(values).reshape(self.__array.shape)

    def mathematical_operations(self):
        if not self.__check_array():
            return

        print("\nMathematical Operations ")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Dot Product")
        print("6. Matrix Multiplication")

        choice = input("Enter your choice: ")

        try:
            if choice in ["1", "2", "3", "4"]:
                if self.__array.ndim != 1 and self.__array.ndim != 2:
                    print("This operation is available for 1D and 2D arrays.")
                    return

                second = self.get_second_array()

                if second is None:
                    return

                if choice == "1":
                    result = self.__array + second
                    name = "Addition"

                elif choice == "2":
                    result = self.__array - second
                    name = "Subtraction"

                elif choice == "3":
                    result = self.__array * second
                    name = "Multiplication"

                else:
                    if np.any(second == 0):
                        print("Division by zero is not allowed.")
                        return

                    result = self.__array / second
                    name = "Division"

                print("\nOriginal Array:")
                print(self.__array)
                print("\nSecond Array:")
                print(second)
                print(f"\nResult of {name}:")
                print(result)

            elif choice in ["5", "6"]:
                if self.__array.ndim != 2:
                    print("This operation requires a 2D array.")
                    return

                rows = int(input("Enter rows of second matrix: "))
                cols = int(input("Enter columns of second matrix: "))

                if rows != self.__array.shape[1] or cols <= 0:
                    print("Invalid matrix dimensions.")
                    return

                total = rows * cols
                values = list(map(int, input(
                    f"Enter {total} elements: "
                ).split()))

                if len(values) != total:
                    print("Incorrect number of elements.")
                    return

                second = np.array(values).reshape(rows, cols)

                if choice == "5":
                    result = np.dot(self.__array, second)
                    print("\nDot Product:")
                else:
                    result = np.matmul(self.__array, second)
                    print("\nMatrix Multiplication:")

                print(result)

            else:
                print("Invalid choice!")

        except ValueError:
            print("Please enter valid numbers.")

    def combine_or_split(self):
        if not self.__check_array():
            return

        print("\n Combine or Split Arrays")
        print("1. Combine Arrays")
        print("2. Split Array")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                if self.__array.ndim == 1:
                    total = int(input("Enter number of elements: "))

                    if total <= 0:
                        print("Size must be positive.")
                        return

                    values = list(map(int, input(
                        "Enter elements: "
                    ).split()))

                    if len(values) != total:
                        print("Incorrect number of elements.")
                        return

                    second = np.array(values)
                    result = np.concatenate((self.__array, second))

                else:
                    rows = int(input("Enter rows of second array: "))

                    if rows <= 0:
                        print("Rows must be positive.")
                        return

                    shape = (rows,) + self.__array.shape[1:]
                    total = int(np.prod(shape))

                    values = list(map(int, input(
                        f"Enter {total} elements: "
                    ).split()))

                    if len(values) != total:
                        print("Incorrect number of elements.")
                        return

                    second = np.array(values).reshape(shape)
                    result = np.concatenate(
                        (self.__array, second), axis=0
                    )

                print("\nOriginal Array:")
                print(self.__array)
                print("\nSecond Array:")
                print(second)
                print("\nCombined Array:")
                print(result)

            elif choice == "2":
                parts = int(input("Enter number of parts: "))

                if parts <= 0 or parts > self.__array.shape[0]:
                    print("Invalid number of parts.")
                    return

                result = np.array_split(self.__array, parts, axis=0)

                print("\nSplit Arrays:")
                for i, part in enumerate(result, 1):
                    print(f"Part {i}:")
                    print(part)

            else:
                print("Invalid choice!")

        except ValueError:
            print("Please enter valid values.")

    def search_sort_filter(self):
        if not self.__check_array():
            return

        print("\n--- Search, Sort and Filter ---")
        print("1. Search a Value")
        print("2. Sort the Array")
        print("3. Filter Values")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                value = float(input("Enter value to search: "))
                positions = np.argwhere(self.__array == value)

                if len(positions) > 0:
                    print("Value found!")
                    print("Positions:")
                    print(positions)
                else:
                    print("Value not found.")

            elif choice == "2":
                print("\nOriginal Array:")
                print(self.__array)

                order = input("1. Ascending  2. Descending: ")

                if order == "1":
                    result = np.sort(self.__array, axis=-1)
                elif order == "2":
                    result = np.sort(self.__array, axis=-1)[..., ::-1]
                else:
                    print("Invalid choice!")
                    return

                print("\nSorted Array:")
                print(result)

            elif choice == "3":
                print("1. Greater than")
                print("2. Less than")
                print("3. Equal to")

                condition = input("Choose condition: ")
                value = float(input("Enter value: "))

                if condition == "1":
                    result = self.__array[self.__array > value]
                elif condition == "2":
                    result = self.__array[self.__array < value]
                elif condition == "3":
                    result = self.__array[self.__array == value]
                else:
                    print("Invalid choice!")
                    return

                print("\nFiltered Values:")
                print(result)

            else:
                print("Invalid choice!")

        except ValueError:
            print("Please enter a valid number.")

    def aggregates_statistics(self):
        if not self.__check_array():
            return

        print("\n- Aggregates and Statistics ")
        print("1. Sum")
        print("2. Mean")
        print("3. Median")
        print("4. Standard Deviation")
        print("5. Variance")
        print("6. Minimum")
        print("7. Maximum")
        print("8. Percentiles")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Sum:", np.sum(self.__array))

        elif choice == "2":
            print("Mean:", np.mean(self.__array))

        elif choice == "3":
            print("Median:", np.median(self.__array))

        elif choice == "4":
            print("Standard Deviation:", np.std(self.__array))

        elif choice == "5":
            print("Variance:", np.var(self.__array))

        elif choice == "6":
            print("Minimum:", np.min(self.__array))

        elif choice == "7":
            print("Maximum:", np.max(self.__array))

        elif choice == "8":
            percentile = float(input("Enter percentile (0-100): "))

            if 0 <= percentile <= 100:
                print(
                    f"{percentile}th Percentile:",
                    np.percentile(self.__array, percentile)
                )
            else:
                print("Enter a percentile between 0 and 100.")

        else:
            print("Invalid choice!")

    def correlation(self):
        if not self.__check_array():
            return

        print("\n-Correlation Coefficient ")

        try:
            values = list(map(float, input(
                f"Enter {self.__array.size} elements for second array: "
            ).split()))

            if len(values) != self.__array.size:
                print("Incorrect number of elements.")
                return

            second = np.array(values).reshape(self.__array.shape)

            first_flat = self.__array.flatten()
            second_flat = second.flatten()

            if np.std(first_flat) == 0 or np.std(second_flat) == 0:
                print("Correlation cannot be calculated for constant arrays.")
                return

            result = np.corrcoef(first_flat, second_flat)[0, 1]

            print("\nFirst Array:")
            print(self.__array)

            print("\nSecond Array:")
            print(second)

            print("\nCorrelation Coefficient:", result)

        except ValueError:
            print("Please enter valid numbers.")

    def main_menu(self):
        DataAnalytics.welcome()

        while True:
            print(" MAIN MENU")
            print("1. Create a NumPy Array")
            print("2. Perform Mathematical Operations")
            print("3. Combine or Split Arrays")
            print("4. Search, Sort, or Filter Arrays")
            print("5. Compute Aggregates and Statistics")
            print("6. Correlation Coefficient")
            print("7. Indexing and Slicing")
            print("8. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.create_array()

            elif choice == "2":
                self.mathematical_operations()

            elif choice == "3":
                self.combine_or_split()

            elif choice == "4":
                self.search_sort_filter()

            elif choice == "5":
                self.aggregates_statistics()

            elif choice == "6":
                self.correlation()

            elif choice == "7":
                self.indexing_slicing()

            elif choice == "8":
                print("\nThank you for using NumPy Analyzer!")
                print("Goodbye!")
                break

            else:
                print("Invalid choice! Please try again.")


if __name__ == "__main__":
    analyzer = DataAnalytics()
    analyzer.main_menu()
