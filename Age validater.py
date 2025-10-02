# [Age checker]
# [Dylan McVey]
# [02/10/2025]
# AS Computer Science

# enters a person's age
def inputAge():
    try:
        age = int(input("Enter age : "))
        return age
    
    except Exception as e:
        print("Error occurred:", e )

# checking the age is between 0 - 130
def checkAge(agePerson):
    try:
        while (agePerson < 0 or agePerson> 130):
            print('Age must be wrong')
            agePerson = inputAge()
        return agePerson
          
    except Exception as e:
        print("Error occurred:", e )

# output age
def outputResult(agePerson):
    try:
        print(f"Your age has been confirmed at {agePerson}")   
    except Exception as e:
        print("Error occurred:", e )

# [comment]
def main():
    try:
        agePerson = inputAge()
        agePerson = checkAge(agePerson)
        outputResult(agePerson)
           
    except Exception as e:
        print("Error occurred:", e )    

if (__name__ == "__main__"):
    main()
