# You are building a smart thermostat system :
# 1 if the device_status  is "active"
# And temperature > 35  -> Warm : "High Temperature Alert"
# Else "Temperature Normal"
# 2 if device is off -> "Device is Offline"

# This is in active case 
device_status = "active"
temperature = 40
# This is the nesting if else 
if device_status == "active":
    if temperature > 35:
        print("High Temperature Alert!")
    else:
        print("Temperature Normal")
else:
    print("Device is Offline")

# This is in deactive case 
device_status = "deactive"
temperature = 40
if device_status == "active":
    if temperature > 35:
        print("High Temperature Alert!")
    else:
        print("Temperature Normal")
else:
    print("Device is Offline")



