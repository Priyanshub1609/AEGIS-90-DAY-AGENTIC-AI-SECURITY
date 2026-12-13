# def greet():
#     print("Hello! Welcome to AEGIS:")

# greet()

# # fuction with parameters
# def greet_user(name):
#     print("Welcome to AEGIS,",name)

# greet_user("Priyanshu")
# greet_user("Develepor")

# # function withh return values

# def calculate_total(a,b):
#     result = a + b
#     return result

# answer = calculate_total(100,200)

# print("Total:",answer)



# # mini challange 3
# expenses = [500,250,100,300]
# print(expenses)

# #2.
# expenses.append(450)
# print(expenses)

# #3.
# information = {
#     "name":"Priyanshu",
#     "role":"AI Engineer"
# }
# print(information)

# #4.
# tup_tech = ("Generative AI", "LLM","Agentic AI")
# print(tup_tech)

# #5.
# lang = {"python","English","python","pandas"}
# print(lang)

# total_expenses = sum(expenses)
# print("Total expenses:", total_expenses)

expenses = [100, 350, 700, 1500, 2000]

for expense in expenses:

    if expense <= 500:
        print(expense, "- Low")

    elif expense <= 1000:
        print(expense, "- Medium")

    else:
        print(expense, "- High")



total_expense = sum(expenses)
print(f"Total Expense: {total_expense}")
