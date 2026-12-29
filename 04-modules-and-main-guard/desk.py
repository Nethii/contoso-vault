# from <module_name> import <function_name>
# i can add alias by changing the function name. like add_tax as bob
# can import multiple functions and modules using comma,
from fares import add_tax

# understanding:
# - eventhough I only imported the add_tax fuction from fares.py, the entire module runs before the important function runs

print("Ticket:", add_tax(2400))