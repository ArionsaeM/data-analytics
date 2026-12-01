import random

products = ['Laptop', 'Monitor', 'Keyboard', 'Mouse', 'Webcam',
            'Headset', 'Docking Station', 'USB Hub', 'Desk Lamp', 'Surge Protector']

product_of_day = random.choice(products)
print('Product of the Day:', product_of_day)

survey_products = random.sample(products, 3)
print('Survey products:', survey_products)

random.shuffle(products)
print('Shuffled products:', products)

transactions = random.randint(50, 300)
print('Daily transaction count:', transactions)
