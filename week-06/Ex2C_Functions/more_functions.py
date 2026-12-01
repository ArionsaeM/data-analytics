def display_mailing_label(name, address, city, state, zip):
    print(name)
    print(address)
    print(f'{city}, {state} {zip}')
    print()


def add_numbers(*numbers):
    expression = ' + '.join(map(str, numbers))
    print(f'{expression} = {sum(numbers)}')


def display_receipt(total_due, amount_paid):
    print(f'Total Due: ${total_due:.2f}')
    print(f'Amount Paid: ${amount_paid:.2f}')
    print()
    if amount_paid < total_due:
        balance = total_due - amount_paid
        print(f'Remaining Balance: ${balance:.2f}')
    else:
        change = amount_paid - total_due
        print(f'Change Due: ${change:.2f}')
    print()


display_mailing_label('Jordan Lee', '120 Oak Street', 'Buffalo', 'NY', '14201')
display_mailing_label('Taylor Reed', '85 Maple Avenue', 'Jamaica', 'NY', '11432')

add_numbers(4)
add_numbers(4, 6)
add_numbers(4, 6, 8, 10)
print()

display_receipt(25, 30)
display_receipt(25, 25)
display_receipt(25, 20)
