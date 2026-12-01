class Restaurant:
    '''Stores a restaurant's name and the type of food it serves.'''

    def __init__(self, rest_name, food_type):
        self.rest_name = rest_name
        self.food_type = food_type

    def describe_rest(self):
        print(f'{self.rest_name} serves {self.food_type}.')

    def rest_open(self):
        print(f'{self.rest_name} is open.')


pizza_shop = Restaurant('Main Street Pizza', 'pizza')
taco_shop = Restaurant('Sunset Tacos', 'Mexican food')
sushi_shop = Restaurant('Sakura Sushi', 'Japanese food')

pizza_shop.describe_rest()
pizza_shop.rest_open()
taco_shop.describe_rest()
taco_shop.rest_open()
sushi_shop.describe_rest()
sushi_shop.rest_open()
