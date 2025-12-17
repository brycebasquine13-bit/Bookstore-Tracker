LOW_PPE = 200.0
HIGH_EXPENSE_SHARE = 0.50
LOW_NET_MARGIN = 0.005

def get_number_of_weeks():
    while True:
        weeks = int(input('Enter number of weeks to track'))
        if weeks > 0:
            return weeks 
        else: 
            print('Invalid number')

def get_week_data():
        while True:
            books_sold = int(input('Enter books sold'))
            if books_sold >= 0:
                break
            else:   
                print('Number must be 0 or higher')
                
      
        while True:
            avg_book_price = float(input('Enter average book price'))
            if avg_book_price >= 0:
                break
            else:   
                print('Number must be 0 or higher')
                
      
        while True:
            operating_expenses = float(input('Enter expenses'))
            if operating_expenses >= 0:
                break
            else:        
                print('Number must be 0 or higher')
                
    
        while True:
           number_employees = int(input('Enter number of employees'))
           if number_employees >= 0:
                break
           else:
                print('Number must be 0 or higher')
                
    
        while True:
           tax_rate = float(input('Enter tax rate (as a percentage, 1-100):'))
           if 1 <= tax_rate <= 100:
                break
           else:
                 print('Invalid tax rate')
                
        
        return books_sold, avg_book_price, operating_expenses, number_employees, tax_rate

def compute_week_metrics(books_sold, avg_book_price, operating_expenses, number_employees, tax_rate
    ):
    revenue = books_sold * avg_book_price 
    profit_before_tax = revenue - operating_expenses
    if profit_before_tax > 0:
        tax_owed = profit_before_tax * (tax_rate / 100)
    else:
        tax_owed = 0.0 
    net_profit = profit_before_tax - tax_owed
    if number_employees > 0:
        profit_per_employee = net_profit / number_employees
    else:
        profit_per_employee = "N/A" 
    
    return revenue, profit_before_tax, net_profit, tax_owed, profit_per_employee

def update_totals(
    revenue, expenses, tax, net_profit, profit_per_employee, total_revenue, total_expenses,
    total_tax, total_net_profit, total_books_sold, profitable_weeks, loss_weeks,
    smallest_profit, largest_profit, total_profit_per_employee, ppe_count, books_sold
    ):
    
    total_revenue += revenue
    total_expenses += expenses
    total_tax += tax
    total_net_profit += net_profit
    total_books_sold += books_sold

    if net_profit > 0:
         profitable_weeks += 1
    else:
         loss_weeks += 1
    
    if smallest_profit is None or net_profit < smallest_profit:
         smallest_profit = net_profit
    if largest_profit is None or net_profit > largest_profit:
         largest_profit = net_profit
    
    if profit_per_employee is not None:
        total_profit_per_employee += profit_per_employee
        ppe_count += 1 

    return (total_revenue,
            total_expenses,
            total_tax,
            total_net_profit,
            total_books_sold,
            profitable_weeks,
            loss_weeks,
            smallest_profit,
            largest_profit,
            total_profit_per_employee
            )

def give_advice(total_revenue, total_expenses, total_net_profit,
                total_profit_per_employee, ppe_count):
    
    if ppe_count > 0:
        avg_ppe = total_profit_per_employee / ppe_count
    else:
        avg_ppe = 0
    
    if total_revenue > 0:
        net_margin = total_net_profit / total_revenue
        expense_share = total_expenses / total_revenue
    else:
        net_margin = 0
        expense_share = 0

    if avg_ppe < LOW_PPE:
        print('Try to improve efficiency')
    if expense_share > HIGH_EXPENSE_SHARE:
        print('Try to cut expenses')
    if net_margin < LOW_NET_MARGIN:
        print('Find a way to increase sales')

def show_report(total_revenue, total_expenses, total_tax, total_net_profit, profitbale_weeks,
                loss_weeks, smallest_profit, largest_profit, total_profit_per_employee, ppe_count):
    
    print('\n--- Final Report ---')
    print(f'Total Revenue: ${total_revenue:.2f}')
    print(f'Total expenses: ${total_expenses:.2f}')
    print(f'Total tax paid: ${total_tax:.2f}')
    print(f'Total net profit: ${total_net_profit:.2f}')
    print(f'Profitable weeks: {profitbale_weeks}')
    print(f'Weeks loss: {loss_weeks}')
    print(f'Smallest weekly profit: ${smallest_profit:.2f}')
    print(f'Largest weekly profit: ${largest_profit:.2f}')

    if ppe_count > 0:
        avg_ppe = total_profit_per_employee / ppe_count
        print(f'AVG profit per employee: ${avg_ppe:.2f}')
    else:
        print('AVG profit per employee is N/A')

def print_profit_bar(net_profit):

    if net_profit > 0:
        print('Profit bar: ',end='')

    if net_profit > 0:
        num_symbols = int(net_profit / 100)
        for i in range(num_symbols):
            print('#',end='')
    elif net_profit < 0:
        num_symbols = int(-net_profit / 100)
        for i in range(net_profit):
            print('-',end='')
    else:
        print('0',end='')

def main():
    print('Welcome my friend')

    week = get_number_of_weeks()
    avg_book_price = 0.0
    
    total_revenue = 0.0
    total_expenses= 0.0
    total_tax = 0.0
    total_net_profit = 0.0
    total_books_sold = 0
    profitable_weeks = 0
    loss_weeks = 0
    smallest_profit = None
    largest_profit = None
    total_profit_per_employee = 0.0
    ppe_count = 0

    for week in range(1, week + 1):
        print(f'\n--- Week {week} ---')

    books_sold, avg_book_price, operating_expenses, number_employees, tax_rate = get_week_data()

    revenue, profit_before_tax, tax_owed, net_profit, profit_per_employee = compute_week_metrics(
    books_sold, avg_book_price, operating_expenses, number_employees, tax_rate
    )

    (total_revenue,total_expenses,total_tax,total_net_profit,total_books_sold,profitable_weeks,
    loss_weeks,smallest_profit,largest_profit,total_profit_per_employee) = update_totals(
    revenue, operating_expenses, tax_owed, net_profit, profit_per_employee, total_revenue, total_expenses,
    total_tax, total_net_profit, total_books_sold, profitable_weeks, loss_weeks,
    smallest_profit, largest_profit, total_profit_per_employee, ppe_count, books_sold
    )

    give_advice(total_revenue, total_expenses, total_net_profit, total_profit_per_employee, ppe_count)

    show_report(total_revenue, total_expenses, total_tax, total_net_profit, profitable_weeks,
            loss_weeks, smallest_profit, largest_profit, total_profit_per_employee, ppe_count)


main() 





        

    

    



     
     
           
           
    
            
        
    
            
      
            
         



    
    



    
        
