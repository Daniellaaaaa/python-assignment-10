# ===== TASK 1: Password Validator =====
# Create a custom WeakPasswordError exception
# The function should validate password strength and raise WeakPasswordError if:
# - Password is less than 8 characters
# - Password doesn't contain at least one digit
# If input is empty, raise ValueError with message "Error: password cannot be empty"
# Keep asking until a valid password is entered

print("=== Task 1: Password Validator ===")
print("Password must be at least 8 characters and contain at least one digit\n")

class WeakPasswordError(Exception):
    pass

def validate_password(prompt):
    flag=True
    while flag:    
        try:
            enter_password=input(prompt)
            a_digit=False
            for char in enter_password:
                if char >= "0" and char <= "9":
                    a_digit=True

            if len(enter_password)==0:
                raise ValueError
            elif len(enter_password)<8:
                raise WeakPasswordError
            elif a_digit==False and len(enter_password)>8:
                raise WeakPasswordError
            else:
                flag=False
                return enter_password
            
        except ValueError:
            print("Error: password cannot be empty")
        except WeakPasswordError:
            print("Error: Weak Password")
        except Exception:
            print("Oops! Something happened")        

password = validate_password("Enter your password: ")
print(f"Password accepted: {'*' * len(password)}")
print()