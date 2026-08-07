class Solution:
    def pattern9(self, n):

        # Upper pyramid
        for i in range(n):

            # spaces
            for j in range(n-i-1):
                print(" ", end="")

            # stars
            for k in range(2*i+1):
                print("*", end="")

            print()

        # Lower inverted pyramid
        for i in range(n):

            # spaces
            for j in range(i):
                print(" ", end="")

            # stars
            for k in range(2*(n-i)-1):
                print("*", end="")

            print()