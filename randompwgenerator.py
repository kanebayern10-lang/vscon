# random password generator

import random
import string
def generate_password():
    length=int(input("enter the length of your desired pasword =").strip())
    include_uppercase=input("do u want to include uppercase? (yes \ no)").strip().lower()
    include_lowercase=input("do u want to include lowercase? (yes\ no)").strip().lower()
    include_digits=input("do u want to include digits? (yes\ no)").strip().lower()
    include_special=input("do u want to include special characters? (yes\ no)").strip().lower()

    if length<4:
        print("pw must be atleast of 4 characters: ")
        return
    lower=string.ascii_lowercase if include_lowercase== "yes" else ""
    # ascii_lowercase gives us all the lower case letters
    upper=string.ascii_uppercase if include_uppercase== "yes" else ""
    special=string.punctuation if include_special== "yes" else ""
    digits=string.digits if include_digits== "yes" else ""
    all_characters=upper+lower+special+digits

  
    req_characters = []
    # above is  alist and now  wemake sure that we include atleats one of all characters
    if include_uppercase == "yes":
        req_characters.append(random.choice(upper))
        # add one up case value to req character
    if include_lowercase == "yes":
        req_characters.append(random.choice(lower))
    if include_special == "yes":
        req_characters.append(random.choice(special))
    if include_digits == "yes":
        req_characters.append(random.choice(digits))
    #  from above we have 4 diff characters fixed
    remaining_length= length-len(req_characters)
    password=req_characters

    for idx in range(remaining_length):
        character=random.choice(all_characters)
        password.append(character)

    random.shuffle(password)
    # will suffle our password
    passwordinstring="".join(password)
    # it will combine all ch of a strig and here if wehad "," means it will put , betn every ch of our string
    return passwordinstring  
      
password=generate_password()
print(password)