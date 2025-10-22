# This code is written in python
# The pandas library is used for data processing and to read data files
import pandas as pd 
#The matplotlib library is used to plot histograms and scatter plots
import matplotlib.pyplot as plt
# The GWCutilities has functions to help format data printed to the console
import GWCutilities as util

# Read a comma separated values (CSV) files into a variable
# as a pandas DataFrame
lwd=pd.read_csv("livwell135.csv")

# Print out the number of rows and columns
print(lwd.shape)

#  basic colors:
# 'blue', 'green', 'red', 'cyan', 'magenta', 'yellow', 'black', 'white'

#Context
print('In Vietnam, many people grow rice in rural areas')
print('The government started issuing individual plots of land to households in 1993, At first, land use certificates was only issued under the name of a male head of household, but later allowed them to be issued under the names of both couples.')
print('The land ownership of women peaked around 2015 and has been trending downwards recently.')
print(' ')

#Character
print(' Minh Nguyet and her husband are a young couple in a rural area.')
print('They moved back to the countryside to take care of their elderly, sick parents.')
print('They are planning to acquire a plot of land and take on farming')
print(' ')

#Context
print('Both are healthy and have saved up a decent amount of money')
print('They are very anxious about the whole process since it is their first time acquiring land.')
print('They are wondering whose name the land should go under. One of their relatives told her husband to own land jointly with an uncle who has more farming experience')
print(' ')

#Questions
print('What are some reasons people couples put both their names the land use certicate or why couples only put the names of male relatives on the certificate?')
print('These questions would help answer the question of why less women are owning land')

oneCountryBooleanList = lwd["country_name"]=="Vietnam"
oneCountryData = lwd.loc[oneCountryBooleanList]

# create a scatter plot
plt.scatter(lwd["year"],lwd["DP_owns_land_p"],color="red")

# add a title to the plot
plt.title("Percent of women owning land alone or jointly in Vietnam")

#Label the x-axis
plt.xlabel("Year")

# label the y-axis
plt.ylabel("Women who are houseowners (%)")

# show the plot
plt.ylim(0,100)
plt.show()
