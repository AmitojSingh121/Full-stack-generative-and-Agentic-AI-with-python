# In this section we find out the total
# cup sold 
# Any Sale Above the 5 I want to calculate the sum
# of that
# <generator object <genexpr> at 0x000001BF61841220>
# generator streamline the object
daily_sales = [5 , 10 , 20 , 25 , 30 , 3 , 8]
total_cups = [sale for sale in daily_sales if sale >= 5]
print(total_cups)

# We create the other Example 
Sim_companies = ["Airtel" , "Jio" , "Vodafone" , "BSNL" , "Airtel"]
total_Sim_Card_Companies = filter(simsale for simsale in Sim_companies if "Airtel"== "Airtel") 
print(total_Sim_Card_Companies)