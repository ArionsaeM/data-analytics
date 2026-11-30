#Arionsae McCutcheon 
#Lab 3 - Exercise 4C

list = ['apples', 'oranges', 'grapes', 'pineapples', 'cherries' ]



for i, list in enumerate(list, start=1):
    if {i} == 1:
        print (f' {1}.{list} <-top pick!')
    else:
        print (f'{i  }. {list}')     