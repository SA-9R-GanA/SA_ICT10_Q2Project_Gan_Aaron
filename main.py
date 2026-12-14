from pyscript import display, document

Assign_abbrev = {
    "Dr1":("Drill 1",    "Oct. 5, 2026",   "[Error: Assignment was taken in the OB Digi]"),
    "Dr2":("Drill 2",     "Oct. 19, 2026",  "https://sa-9r-gana.github.io/SA_ICT10_Q2Drill2_Gan_Aaron/"),
    "Sw1":("Seatwork 1",   "Oct. 26, 2026",  "https://sa-9r-gana.github.io/SA_ICT10_Q2Seatwork1_Gan_Aaron/"),
    "Sw2":("Seatwork 2",   "Nov. 23, 2026",  "[Error: Assignment was taken in the OB Digi]"),
    "St":("Skills Test",    "Nov. 9, 2026",  "https://sa-9r-gana.github.io/SA_ICT10Ruby_Q2SkillsTest_Gan_Aaron/"),
    "Proj":("Project",   "Dec. 10, 2026",  "[Error: You're looking at it right now]")

}

def element_checker(e):
    document.getElementById('result').innerHTML = " "
    element1 = document.getElementById('proj_name').value.strip().title()

    result = Assign_abbrev.get(
        element1,
        ("Assignment not found", "-", "-")
    )

    document.getElementById('result').innerHTML = f"""
<b>Abbreviation:</b> {element1}<br>
<b>Assignment:</b> {result[0]}<br>
<b>Date Issued:</b> {result[1]}<br>
<b>URL:</b> {result[2]}<br>
"""