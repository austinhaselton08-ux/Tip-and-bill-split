while True:
  try:
    amount = float(input("Please enter the Bill amount: "))
    percentage = float(input("Please enter tip percentage: "))
    people = int(input("Please enter the number of customers: "))
  except ValueError:
    print("please enter a number.")
    continue
  except:
    print("An error occured!")
    continue
  if people < 1:
    print("There must be atleast 1 person.")
    continue
  
  totalBill = amount * (1 + percentage / 100)
  amountPerPerson = totalBill / people
  print(f"Total with tip: ${totalBill:.2f}")
  print(f"Each person owes: ${amountPerPerson:.2f}")
  break
  
