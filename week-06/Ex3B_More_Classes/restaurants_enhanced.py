class Restaurant:
    '''Stores a restaurant's name and the type of food it serves.'''

    def __init__(self, rest_name, food_type):
        self.rest_name = rest_name
        self.food_type = food_type
        self.number_served = 0
        self.customer_ratings = []

    def describe_rest(self):
        print(f'{self.rest_name} serves {self.food_type}.')

    def rest_open(self):
        print(f'{self.rest_name} is open.')

    def add_num_served(self):
        customers = int(input('How many customers served today? '))
        self.number_served += customers

    def print_num_served(self):
        print(f'{self.rest_name} has served {self.number_served} customers')

    def customer_rating(self):
        rating = input('How would you rate your experience today on a scale of 1-5 (5 being excellent)? ')
        while rating not in ['1', '2', '3', '4', '5']:
            rating = input('Please enter a whole number from 1 to 5: ')

        rating = int(rating)
        self.customer_ratings.append(rating)
        average = sum(self.customer_ratings) / len(self.customer_ratings)
        print(f'Your rating was {rating}. The average rating for this restaurant is {average:.2f}')


pizza_shop = Restaurant('Main Street Pizza', 'pizza')
taco_shop = Restaurant('Sunset Tacos', 'Mexican food')
sushi_shop = Restaurant('Sakura Sushi', 'Japanese food')

pizza_shop.describe_rest()
pizza_shop.rest_open()
taco_shop.describe_rest()
taco_shop.rest_open()
sushi_shop.describe_rest()
sushi_shop.rest_open()

pizza_shop.print_num_served()
pizza_shop.add_num_served()
pizza_shop.add_num_served()
pizza_shop.add_num_served()
pizza_shop.print_num_served()
pizza_shop.customer_rating()
pizza_shop.customer_rating()
pizza_shop.customer_rating()

taco_shop.print_num_served()
taco_shop.add_num_served()
taco_shop.add_num_served()
taco_shop.add_num_served()
taco_shop.print_num_served()
taco_shop.customer_rating()
taco_shop.customer_rating()
taco_shop.customer_rating()

sushi_shop.print_num_served()
sushi_shop.add_num_served()
sushi_shop.add_num_served()
sushi_shop.add_num_served()
sushi_shop.print_num_served()
sushi_shop.customer_rating()
sushi_shop.customer_rating()
sushi_shop.customer_rating()
