class Solution:
    def pattern(self, n):

        # Upper triangle
        for i in range(n):

            # Spaces
            for j in range(n-i-1):
                print(" ", end="")

            # Stars
            for j in range(2*i+1):
                print("*", end="")

            print()

        # Lower triangle
        for i in range(n):

            # Spaces
            for j in range(i):
                print(" ", end="")

            # Stars
            for j in range(2*n-2*i-1):
                print("*", end="")

            print()