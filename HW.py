class Reverse():
    def __init__(self, s=""):
        self.s = s

    def getreversed (self):
        return self.s[::-1]
    
word = input("Enter a message: ")
reversed = Reverse(word)

print("Original message is: ", word)
print("Reversed message is: ", reversed.getreversed())