
amount, percentage , people = map(int, input("Enter Bill amount, tip percentage and amount of customers: ").split())

def total(amount , percentage):
  totalBill = amount * (percentage / 100)