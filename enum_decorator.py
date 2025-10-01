from enum import Enum

def enum_dec(cls):
    members = {}

    for name, value in cls.__dict__.items():
        if not name.startswith("__"):
            members[name] = value

    
    return Enum(cls.__name__, members)
    
@enum_dec
class AccountType:
    SAVINGS="savings"
    CURRENT="current"


print(AccountType.SAVINGS.value)    