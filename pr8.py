import numpy as np


class NumpyAnalyzer:

    def __init__(self):
        self.data = np.array([])

    def update_array(self, values):
        self.data = np.array(values)

    def display_array(self):
        print("\nCurrent Array:")
        print(self.data)

    @staticmethod
    def welcome():
        print("\nWelcome to NumPy Analyzer!")

    @classmethod
    def project_title(cls):
        print("\nNumPy Analyzer")

    @classmethod
    def create_from_data(cls, values):
        obj = cls()
        obj.update_array(values)
        return obj

  
    def create_array(self):

        print("\nSelect Array Dimension")
        print("1. One Dimensional")
        print("2. Two Dimensional")
        print("3. Three Dimensional")

        choice = int(input("Enter choice: "))

        if choice == 1:
            size = int(input("How many elements? "))
            values = list(map(int, input("Enter values: ").split()))

            self.update_array(values)

        elif choice == 2:
            r = int(input("Enter rows: "))
            c = int(input("Enter columns: "))

            values = list(map(int, input("Enter elements: ").split()))

            self.update_array(np.array(values).reshape(r, c))

        elif choice == 3:
            l = int(input("Enter layers: "))
            r = int(input("Enter rows: "))
            c = int(input("Enter columns: "))

            values = list(map(int, input("Enter elements: ").split()))

            self.update_array(np.array(values).reshape(l, r, c))

        else:
            print("Invalid selection!")
            return

        print("\nArray created successfully!")
        self.display_array()

    
    def indexing_slicing(self):

        if self.data.size == 0:
            print("Create an array first.")
            return

        print("\n1. Indexing")
        print("2. Slicing")
        print("3. Back")

        choice = int(input("Select operation: "))

        if choice == 1:

            if self.data.ndim == 1:
                index = int(input("Enter index: "))
                print("Element:", self.data[index])

            elif self.data.ndim == 2:
                row = int(input("Enter row index: "))
                col = int(input("Enter column index: "))

                print("Element:", self.data[row, col])

            else:
                layer = int(input("Enter layer: "))
                row = int(input("Enter row: "))
                col = int(input("Enter column: "))

                print("Element:", self.data[layer, row, col])

        elif choice == 2:

            if self.data.ndim == 1:
                start = int(input("Start index: "))
                end = int(input("End index: "))

                print(self.data[start:end])

            elif self.data.ndim == 2:
                rs = int(input("Starting row: "))
                re = int(input("Ending row: "))
                cs = int(input("Starting column: "))
                ce = int(input("Ending column: "))

                print(self.data[rs:re, cs:ce])

            else:
                ls = int(input("Starting layer: "))
                le = int(input("Ending layer: "))
                rs = int(input("Starting row: "))
                re = int(input("Ending row: "))
                cs = int(input("Starting column: "))
                ce = int(input("Ending column: "))

                print(self.data[ls:le, rs:re, cs:ce])

        elif choice == 3:
            return

        else:
            print("Invalid choice!")

    
    def mathematical_operation(self):

        if self.data.size == 0:
            print("Create an array first.")
            return

        print("\n1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Dot Product")
        print("6. Matrix Multiplication")

        choice = int(input("Enter choice: "))

        if choice in [1, 2, 3, 4]:

            size = self.data.size

            values = list(map(int, input(
                f"Enter {size} elements: ").split()))

            second = np.array(values).reshape(self.data.shape)

            if choice == 1:
                result = np.add(self.data, second)

            elif choice == 2:
                result = np.subtract(self.data, second)

            elif choice == 3:
                result = np.multiply(self.data, second)

            else:
                result = np.divide(self.data, second)

            print("\nFirst Array:")
            print(self.data)

            print("\nSecond Array:")
            print(second)

            print("\nResult:")
            print(result)

        elif choice == 5:

            if self.data.ndim != 1:
                print("Dot product requires 1D arrays.")
                return

            values = list(map(int, input(
                f"Enter {self.data.size} elements: ").split()))

            second = np.array(values)

            print("Dot Product:", np.dot(self.data, second))

        elif choice == 6:

            if self.data.ndim != 2:
                print("Matrix multiplication requires a 2D array.")
                return

            rows = self.data.shape[1]
            cols = int(input("Enter columns for second matrix: "))

            values = list(map(int, input(
                f"Enter {rows * cols} elements: ").split()))

            second = np.array(values).reshape(rows, cols)

            print("\nMatrix Multiplication:")
            print(np.matmul(self.data, second))

        else:
            print("Invalid choice!")


    def combine_split(self):

        if self.data.size == 0:
            print("Create an array first.")
            return

        print("\n1. Combine Arrays")
        print("2. Split Array")

        choice = int(input("Enter choice: "))

        if choice == 1:

            values = list(map(int, input(
                f"Enter {self.data.size} elements: ").split()))

            second = np.array(values).reshape(self.data.shape)

            result = np.vstack((self.data, second))

            print("\nCombined Array:")
            print(result)

        elif choice == 2:

            parts = int(input("Enter number of parts: "))

            if parts <= 0:
                print("Number of parts must be positive.")
                return

            result = np.array_split(self.data, parts)

            for i, arr in enumerate(result):
                print(f"\nPart {i + 1}:")
                print(arr)

        else:
            print("Invalid choice!")

    def search_sort_filter(self):

        if self.data.size == 0:
            print("Create an array first.")
            return

        print("\n1. Search")
        print("2. Sort")
        print("3. Filter")

        choice = int(input("Enter choice: "))

        if choice == 1:

            value = int(input("Enter value to find: "))

            positions = np.where(self.data == value)

            if positions[0].size:
                print("Value found at:", positions)
            else:
                print("Value not found.")

        elif choice == 2:

            print("\n1. Ascending")
            print("2. Descending")

            order = int(input("Enter order: "))

            if order == 1:
                result = np.sort(self.data, axis=-1)

            elif order == 2:
                result = np.sort(self.data, axis=-1)[..., ::-1]

            else:
                print("Invalid order!")
                return

            print("\nSorted Array:")
            print(result)

        elif choice == 3:

            value = int(input("Show values greater than: "))

            result = self.data[self.data > value]

            print("\nFiltered Array:")
            print(result)

        else:
            print("Invalid choice!")


    def statistics(self):

        if self.data.size == 0:
            print("Create an array first.")
            return

        print("\n1. Sum")
        print("2. Mean")
        print("3. Median")
        print("4. Standard Deviation")
        print("5. Variance")
        print("6. Minimum")
        print("7. Maximum")
        print("8. Percentile")
        print("9. Correlation")

        choice = int(input("Select operation: "))

        if choice == 1:
            print("Sum:", np.sum(self.data))

        elif choice == 2:
            print("Mean:", np.mean(self.data))

        elif choice == 3:
            print("Median:", np.median(self.data))

        elif choice == 4:
            print("Standard Deviation:", np.std(self.data))

        elif choice == 5:
            print("Variance:", np.var(self.data))

        elif choice == 6:
            print("Minimum:", np.min(self.data))

        elif choice == 7:
            print("Maximum:", np.max(self.data))

        elif choice == 8:

            p = float(input("Enter percentile: "))
            print("Percentile:", np.percentile(self.data, p))

        elif choice == 9:

            if self.data.ndim != 1:
                print("Correlation requires 1D arrays.")
                return

            values = list(map(int, input(
                f"Enter {self.data.size} elements: ").split()))

            second = np.array(values)

            print("\nCorrelation Matrix:")
            print(np.corrcoef(self.data, second))

        else:
            print("Invalid choice!")




NumpyAnalyzer.welcome()
NumpyAnalyzer.project_title()

obj = NumpyAnalyzer()

while True:
    print("Choose an option:")
    print("1. Create a NumPy Array")
    print("2. Perform Mathematical Operations")
    print("3. Combine or Split Arrays")
    print("4. Search, Sort, or Filter Arrays")
    print("5. Compute Aggregates and Statistics")
    print("6. Indexing and Slicing")
    print("7. Exit")
   

    choice = int(input("Enter your choice: "))

    if choice == 1:
        obj.create_array()

    elif choice == 2:
        obj.mathematical_operation()

    elif choice == 3:
        obj.combine_split()

    elif choice == 4:
        obj.search_sort_filter()

    elif choice == 5:
        obj.statistics()

    elif choice == 6:
        obj.indexing_slicing()

    elif choice == 7:
        print("\nThank you for using NumPy Analyzer!")
        break

    else:
        print("Invalid choice! Try again.")
