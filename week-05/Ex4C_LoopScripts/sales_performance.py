#Arionsae McCutcheon
#Lab 4/4 - sales performance 

sales_data = [
    ('Marcus Webb',    'East',   4250.00),
    ('Priya Sharma',   'West',   5875.50),
    ('Deshawn Carter', 'East',   3100.75),
    ('LaTonya Rivers', 'South',  6420.00),
    ('Bob Nguyen',     'West',   4980.25)
]

total_sales = 0 

for name, region, sales in sales_data:
    print (f'{name}({region}): $ {sales:,.2f}')

    if sales > 5000:
        print ('^ Top Performer!')

    total_sales += sales

print (f'Overall total: $ {total_sales:,.2f}')
