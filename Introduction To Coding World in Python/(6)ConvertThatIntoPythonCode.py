# This is a Flow Chart and Algorithm to make a cup of chai. We will convert this algorithm into Python code.
def make_chai():
    # Python code is work on indention. It is used to define the scope of loops, functions, and classes.
    if not kettle_has_water():
        fill_kettle()
        plug_in_kettle()
    boil_kettle()
    if not is_cup_clean():
        wash_cup()
    add_to_cup("tea leaves")
    add_to_cup("sugar")
    pour("boiled water", "cup")
    site("cup")
    serve("chai")

make_chai()

