class Solution:
    def pattern10(self, n):

        #Upper triangle

        for i in range(n):
            #star
            for j in range(i+1):
                print("*",end="")
            print()

        #lower triangle
        for i in range(n):
            #stars
            for  j in range(n-i-1):
                print("*",end="")
            print()