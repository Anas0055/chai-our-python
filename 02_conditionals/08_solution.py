password = "secure1234"

if len(password)< 6:
    strength = "weak"
elif len (password) <=10:
    strength = "medium "
else:
    strength = "strong"

print( "pasword strength is : ", strength)