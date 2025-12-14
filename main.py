from pyscript import display, document

# Defining Club Names
club_names = [
    "Basketball Varsity", 
    "COCC (Cadet Officer Candidate Course)", 
    "Communications Arts Club", 
    "Dance Club",
    "Glee Club",
    "Marching Band",
    "Math Club",
    "Science Club",
    "Social Science Club",
    "Volleyball Varsity"
    ]

# Defining Club Moderators
club_moderators = [
    "Mr. Emilio Alumno",
    "Mr. Denver Martin",
    "Mr. Alfred Cases",
    "Mr. Nicole Gabuya",
    "Ms. Jameelyn Maramag",
    "Ms. Yannis Fernandez",
    "SSgt. Jemima David PA (Res)",
    "Mr. Roberto Lim",
    "Mr. Adrian Ruiz",
    "Mr. Adrian Ruiz"
]

# Club Schedules
club_schedules = [
    "Tuesday and Wednesday 03:00–04:30 PM",
    "Monday 03:00–05:00 PM",
    "Tuesday 03:00–05:00 PM",
    "Monday 02:30–03:00 PM",
    "Tuesday 03:00–04:00 PM",
    "Wednesday 03:00–04:00 PM, Friday 03:00–04:00 PM",
    "Wednesday 02:30–04:30 PM",
    "Tuesday 03:00–04:00 PM",
    "Wednesday 03:00–04:00 PM",
    "Monday 03:00–04:00 PM"
]

# Club Venues
club_venues = [
    "Band Room",
    "High School Music Room",
    "Teatro Preciosa",
    "Room 404",
    "Room 404",
    "Room 406",
    "Quadrangle / Teatro Preciosa",
    "Room 409",
    "Quadrangle",
    "Quadrangle"
]

# Club Member Amount
club_members = [
    "67",
    "67",
    "67",
    "67",
    "67",
    "67",
    "67",
    "67",
    "67",
    "67"
]

# Club Description
club_description = [
    "The Basketball Varsity Club is for students who are passionate about basketball and want to compete at a high level.",
    "The COCC Club is for students interested in military training and leadership development.",
    "The Communications Arts Club is for students interested in media, journalism, and communication skills.",
    "The Dance Club is for students who love to dance and want to learn different styles of dance.",
    "The Glee Club is for students who enjoy singing and performing in a choir setting.",
    "The Marching Band is for students who play musical instruments and want to perform in parades and events.",
    "The Math Club is for students who enjoy solving mathematical problems and participating in math competitions.",
    "The Science Club is for students interested in exploring various scientific fields through experiments and projects.",
    "The Social Science Club is for students who want to learn more about history, geography, and social studies.",
    "The Volleyball Varsity Club is for students who are passionate about volleyball and want to compete at a high level."
]

club_category = [
    "Non-Academic",
    "Non-Academic",
    "Academic",
    "Non-Academic",
    "Non-Academic",
    "Non-Academic",
    "Academic",
    "Academic",
    "Academic",
    "Non-Academic"
]

# Adding the Club Names to the dropdown
for i, club in enumerate(club_names, start=1):
    option = document.createElement("option")
    option.value = str(i)
    option.textContent = club
    document.getElementById("clublist").appendChild(option)


def showClubInfo(e):   
    club_id = document.getElementById("clublist").value

    # Clear outputs
    document.getElementById("club-name-output").innerHTML = ""
    document.getElementById("club-moderator-output").innerHTML = ""
    document.getElementById("club-schedule-output").innerHTML = ""
    document.getElementById("club-venue-output").innerHTML = ""
    document.getElementById("club-members-output").innerHTML = ""
    document.getElementById("club-description-output").innerHTML = ""
    document.getElementById("club-category-output").innerHTML = ""
    if club_id == "0":
        display("⚠️ Please select a club from the list.", target="club-name-output")
        return

    index = int(club_id) - 1
    display(f"{club_names[index]}", target="club-name-output")
    display(f"Moderator: {club_moderators[index]}", target="club-moderator-output")
    display(f"Schedule: {club_schedules[index]}", target="club-schedule-output")
    display(f"Venue: {club_venues[index]}", target="club-venue-output")
    display(f"Members: {club_members[index]}", target="club-members-output")
    display(f"{club_description[index]}", target="club-description-output")
    display(f"Category: {club_category[index]}", target="club-category-output")
    