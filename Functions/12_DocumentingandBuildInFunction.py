# Builts in Function in Python
def chai_flavor(flavor = "masala"):
    # envarted commas
    """
    Return the flavor of chai
    
    """
    chai="ginger"

    return flavor


print(chai_flavor.__doc__)
print(chai_flavor.__name__)

# help(len)

# Make a 1st Example using Build In function
def generate_bill(chai = 0 , samosa = 0):
    """
    Calculate the total bill for chai and samosa 

    :param chai : Number of chai cups(10 rupess each)
    :param samosa : Number of samosa(15 Rupees)
    :return :(total amount , thak you message as string)

    """
    total  = chai*10  + samosa*15
    return total , "Thank You for vising my dhimanskebabpizza.pt"
print(generate_bill())