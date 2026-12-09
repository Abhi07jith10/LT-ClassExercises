def isPalindrome(num):
    num_conv=str(num)
    if num_conv==num_conv[::-1]:
        print("palindrome")
    else:
        print("not")
isPalindrome(-121121)