from pyscript import display
from js import document


units = [2, 4, 2, 4, 5, 3]

def Operation(event):
    try:
    
        eng = float(document.getElementById("Eng").value or 0)
        filo = float(document.getElementById("Filo").value or 0)
        math = float(document.getElementById("Math").value or 0)
        ict = float(document.getElementById("ICT").value or 0)
        ve = float(document.getElementById("VE").value or 0)
        tle = float(document.getElementById("TLE").value or 0)

    
        total_units = sum(units)
        weighted_sum = (
            eng * units[0] +
            filo * units[1] +
            math * units[2] +
            ict * units[3] +
            ve * units[4] +
            tle * units[5] )
        average = weighted_sum / total_units

        
        document.getElementById("show").innerHTML = f"Average: {average:.2f}"

    except Exception:
        document.getElementById("show").innerHTML = "Please enter valid grades only."
        return

    
    student_name = document.getElementById("Fullname").value
    display(f"Student Name: {student_name}", target="output1")
    display(f"English: {eng}", target="output2")
    display(f"Filipino: {filo}", target="output3")
    display(f"Math: {math}", target="output4")
    display(f"ICT: {ict}", target="output5")
    display(f"Values Education: {ve}", target="output6")
    display(f"TLE: {tle}", target="output7")