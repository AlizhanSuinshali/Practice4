#datetime module
import datetime

x = datetime.datetime.now()

print(x)


import datetime

x = datetime.datetime.now()

print(x.year)
print(x.strftime("%A"))


#creating date objects
import datetime

x = datetime.datetime(2020, 5, 17)

print(x)


#Formatting
import datetime

x = datetime.datetime(2018, 6, 1)

print(x.strftime("%B"))


#Time Differences
import datetime

x = datetime.datetime.now()

print(x.strftime("%w"))



import datetime

x = datetime.datetime.now()

print(x.strftime("%M"))

