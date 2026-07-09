common_passwords = {"123456","password", "123456789","12345678","12345","1234567",
    "qwerty", "abc123","password1", "iloveyou", "admin", 
                   }


def check_password(password):
    
    if len(password) < 8:
        print("fail")
    elif password in common_passwords:
         print("password is too common and easily guessed")
    else:
         has_upper = False
         has_lower = False
         has_digit = False
         has_special = False
         for char in password:
          if char.isupper():
             has_upper = True
          elif char.islower():
             has_lower = True
          elif char.isdigit():
             has_digit = True
          elif not char.isalnum():
             has_special = True
         score = has_upper + has_lower + has_digit + has_special
         if score == 4:
            print("Password strength is strong")
         elif score in (2, 3):
            print("Password strength is medium")
         else:
            print("Password strength is weak")

def main():
    password = input("Enter a password to check: ")
    check_password(password)

if __name__ == "__main__":
 main()