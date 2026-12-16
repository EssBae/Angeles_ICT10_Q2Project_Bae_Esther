from pyscript import document

#10 Ruby Student Checker PyScript

students_name = [ "Alyssa Aguilar", "Esther Bae", "Zee Banaag", "Kristoff Bucad", "Shemaiah Cabonilas", "Sashia Chan", "Sydney de Leon", "Sofia Enriquez", "Damien Francisco", "Valeraine Garcia", "Daniella Guintu", "Chia Gutierrez", "Sofia Maglaya", "Denie Manuntag", "Riona Narciso", "Madeline Narciso", "Brixen Rabacca", "Ivan Recabar", "Isabelle Rivera", "Maia Rodolfo", "Matthew Saldana", "Loriz Santos", "Raji Santos", "Jared Silvestre", "Zia Sio", "Lucas Tanglao", "David Tecson", "Jethro Torres", "Rojiniah Tungul", "Kaleb Villanueva", "Andrei Viray" ] # List of confirmed names

def verify(event):
    first = document.getElementById("first_name").value.strip().title() # Gets the first name entered
    last = document.getElementById("last_name").value.strip().title() # Gets the last name entered
    message = document.getElementById("student_result") # Result of verification message

    fullname = first + " " + last # Combine the entered first name and second name 
        
    results = {
        True: "Confirmed! This student is from 10-Ruby",
        False: "Name not found"
}

    message.innerHTML = results[fullname in students_name] # Checks whether or not the fullname exists within the list

#Element Checker PyScript

elements = {
    "Na": {
        "name": "Sodium",
        "number": 11,
        "mass": 22.990,
        "type": "Metal"
    },
    "Cl": {
        "name": "Chlorine",
        "number": 17,
        "mass": 35.45,
        "type": "Non-Metal"
    },
    "O": {
        "name": "Oxygen",
        "number": 8,
        "mass": 15.999,
        "type": "Non-Metal"
    },
    "C": {
        "name": "Carbon",
        "number": 6,
        "mass": 12.011,
        "type": "Non-Metal"
    },
    "Fe": {
        "name": "Iron",
        "number": 26,
        "mass": 55.845,
        "type": "Metal"
    },
    "Cu": {
        "name": "Copper",
        "number": 29,
        "mass": 63.546,
        "type": "Metal"
    },
    "Si": {
        "name": "Silicon",
        "number": 14,
        "mass": 28.085,
        "type": "Metalloid"
    },
    "Be": {
        "name": "Beryllium",
        "number": 4,
        "mass": 9.0122,
        "type": "Metal"
    },
    "B": {
        "name": "Boron",
        "number": 5,
        "mass": 10.81,
        "type": "Metalloid"
    },
    "As": {
        "name": "Arsenic",
        "number": 33,
        "mass": 74.922,
        "type": "Metalloid"
    }
}

def check_element(event):
    symbol = document.getElementById("symbol").value.strip().capitalize() # Gets the symbol entered
    result = document.getElementById("element_result") # Result of the element check

    element = elements.get(symbol)

    result.innerHTML = (
        f"""
            <b>Symbol:</b> {symbol}<br>
            <b>Name:</b> {element.get('name')}<br>
            <b>Atomic Number:</b> {element.get('number')}<br>
            <b>Atomic Mass:</b> {element.get('mass')}<br>
            <b>Classification:</b> {element.get('type')}
        """
        if element is not None else "Error" # I do not want to put all the symbols indicated in the Periodic Table
    ) # Checks whether or not the element exists

# School Club Members Pyscript

output_div = document.querySelector("#output")
message = document.querySelector("#club_member_message")

# Sets of existing club members arranged according to their grade level
Grade_7 = {"Mateo Reyes", "Chloe Tan"}
Grade_8 = {"Isabella Cruz", "Noah Santos"}
Grade_9 = {"Lucas Garcia", "Sofia Mendoza"}
Grade_10 = {"Olivia Ramos", "Gabriel Navarro"}

new_members = set() # An empty set for the newly added members

def show_members():
    member_set = Grade_7 | Grade_8 | Grade_9 | Grade_10 | new_members # Combines all sets into one set
    print(member_set)
    output_div.innerText = ", ".join(sorted(member_set))

def add_member(event):
    first = document.querySelector("#first").value.strip()
    last = document.querySelector("#last").value.strip()

    name = f"{first} {last}" # Combines the first and last name
    valid = bool(first) * bool(last)  # Checks if both inputs contain a name

    messages = {
        True: f"{name} was successfully added!",
        False: "Please enter your first and last name!" # Appears if both inputs are empty
    }

    message.innerText = messages[valid]
    
    new_members.update([name][:valid]) # If valid = True, then a new member is added to the set
    show_members() # Shows the updated set with the newly added member
