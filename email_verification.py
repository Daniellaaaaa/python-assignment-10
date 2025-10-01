# ===== TASK 2: Email Validator =====
# Create a custom InvalidEmailError exception
# The function should validate email format and raise InvalidEmailError if:
# - Email doesn't contain exactly one '@' symbol
# - Email doesn't contain at least one '.' after the '@'
# If input is empty, raise ValueError with message "Error: email cannot be empty"
# Keep asking until a valid email is entered

print("=== Task 2: Email Validator ===")
print("Email must contain '@' and a domain with '.'\n")

class InvalidEmailError(Exception):
    pass

def validate_email(prompt):
    flag=True
    while flag:
        
        try:
            email_address=input(prompt).lower().strip()

            if len(email_address)==0:
                raise ValueError
            
            elif "@" not in email_address:
                raise InvalidEmailError
            elif  email_address.count("@") != 1:
                raise InvalidEmailError
            elif "." not in email_address[email_address.index("@"):]:
                raise InvalidEmailError
            else:
                flag=False
                return email_address
            
        except InvalidEmailError:
            print("Error: Invalid Email Format")
        except ValueError:
            print("Error: email cannot be empty")        
        except Exception:
            print("Oops! Something happened")

email = validate_email("Enter your email: ")
print(f"Email accepted: {email}")
print()