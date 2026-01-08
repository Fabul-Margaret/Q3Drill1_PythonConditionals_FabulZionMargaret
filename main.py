from pyscript import document, display

# This function retrieves input values, computes the average, and displays the result.
def compute_for_average(e):
    output_element = document.getElementById("output1")
    output_element.innerHTML = ""  # Clear previous results

    try:  #used comments from last time to try to improve my code and I saw a method that if i wanted to test a block of code for errors, I could use try and except
        # Retrieve input values
        num1 = document.getElementById("input1").value   
        num2 = document.getElementById("input2").value

        # Check for empty inputs
        if not num1 or not num2:
            raise ValueError("Both input fields must be filled.")

        # Convert inputs to float and calculate the average
        num1 = float(num1)
        num2 = float(num2)
        average = (num1 + num2) / 2
                                                                                #note: since most of my code here is very similar to the original code, I added more error handling and fixed some of the potential issues that may arise from user input.
        # Display the average and pass/fail message
        if average >= 75:
            msg = f"Average: {average:.2f} ✅ Passed"       #did not change a lot here since the original code was already an if else statement
        else:
            msg = f"Average: {average:.2f} ❌ Failed"

        display(msg, target="output1")

    except ValueError as ve:
        # Display error message for invalid inputs
        display(f"Error: {ve}", target="output1")                   #both of these except block will handle the error just in case
    except Exception as ex:                                                                     
        # Handle any other unexpected errors
        display(f"An unexpected error occurred: {ex}", target="output1")

#please check links inside of docs file to see my references :)



        # og code for reference: 

#         from pyscript import document, display

# # This whole function works to retrieve the input values, computes the avg, and gets the result.

# def compute_for_average(e):
#     num1 = float(document.getElementById("input1").value)
#     num2 = float(document.getElementById("input2").value)
#     average = (num1 + num2) / 2

#     #This will display the average and pass/fail message
#     if average >= 75:
#         msg = f"Average: {average:.2f} ✅ Passed" #the .2f is to make the result more tidy pls check doc file to see my full reference

#     else:
#         msg = f"Average: {average:.2f} ❌ Failed"

#     display(msg, target="output1")




# #Made this as a comment as a reference 
#     #result= num1 + num2 
#     #display(result, target="output1")
