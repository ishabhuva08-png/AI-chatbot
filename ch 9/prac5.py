class numbercheck:
    @staticmethod
    def is_even(num):
        return num % 2== 0
    
number = 8
if numbercheck.is_even(number):
    print(f"{number}is even")
else:
    print(f"{number}is odd")
