from pyscript import display, document

# main file for gwa and club info


# ===== GWA CALCULATOR =====
def general_weighted_average(event):
    # clear output
    document.getElementById("student_info").innerText = ""
    document.getElementById("summary").innerText = ""
    document.getElementById("output").innerText = ""

    # get name
    first_name = document.getElementById("first_name").value
    last_name = document.getElementById("last_name").value

    # get grades
    science = float(document.getElementById("science").value)
    math = float(document.getElementById("math").value)
    english = float(document.getElementById("english").value)
    filipino = float(document.getElementById("filipino").value)
    ict = float(document.getElementById("ict").value)
    pe = float(document.getElementById("pe").value)

    # compute gwa
    weighted_sum = (
        science * 5 +
        math * 5 +
        english * 5 +
        filipino * 3 +
        ict * 2 +
        pe * 1
    )

    total_units = 21
    gwa = weighted_sum / total_units

    # show grades
    summary = f"""
    Science: {science}
    Math: {math}
    English: {english}
    Filipino: {filipino}
    ICT: {ict}
    PE: {pe}
    """

    # display result
    display(f"Name: {first_name} {last_name}", target="student_info")
    display(summary, target="summary")
    display(f"General Weighted Average: {gwa:.2f}", target="output")


# ===== CLUB DATA =====
clubs = {
    "Marching Band": {
        "Description": "Music performance club",
        "Meeting Time": "Tuesday & Wednesday 3:00–4:30 PM",
        "Location": "Band Room",
        "Moderator": "Mr. Emilio Alumno",
        "Members": 45
    },
    "Glee Club": {
        "Description": "Vocal and singing club",
        "Meeting Time": "Monday 3:00–5:00 PM",
        "Location": "Music Room",
        "Moderator": "Mr. Denver Martin",
        "Members": 40
    },
    "Dance Club": {
        "Description": "Dance performance and training",
        "Meeting Time": "Tuesday 3:00–5:00 PM",
        "Location": "Teatro Preciosa",
        "Moderator": "Mr. Alfred Cases",
        "Members": 35
    },
    "Math Club": {
        "Description": "Math activities and competitions",
        "Meeting Time": "Monday 2:30–3:00 PM",
        "Location": "Room 404",
        "Moderator": "Mr. Nicole Gabuya",
        "Members": 25
    },
    "Science Club": {
        "Description": "Science experiments and learning",
        "Meeting Time": "Tuesday 3:00–4:00 PM",
        "Location": "Room 404",
        "Moderator": "Ms. Jameelyn Maramag",
        "Members": 30
    }
}


# ===== SHOW CLUB INFO =====
def show_club(event):
    out = document.getElementById("club_output")
    out.innerHTML = ""

    # get selected club
    club_name = document.getElementById("club_select").value

    # no club selected
    if not club_name:
        out.innerHTML = "<p>Please select a club.</p>"
        return

    # show club info
    if club_name in clubs:
        club = clubs[club_name]
        out.innerHTML = f"""
        Club Name: {club_name}<br>
        Description: {club['Description']}<br>
        Meeting Time: {club['Meeting Time']}<br>
        Location: {club['Location']}<br>
        Moderator: {club['Moderator']}<br>
        Members: {club['Members']}
        """
    else:
        out.innerHTML = "No data found"
