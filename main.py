from pyscript import display, document

Basketball = {
    'name': 'Basketball Club',
    'description': 'School team training',
    'meeting_time': 'Monday 3 to 5 PM',
    'location': 'Quadrangle',
    'moderator': 'Coach Mav',
    'members': 32
}

Volleyball = {
    'name': 'Volleyball Club',
    'description': 'Competitive court play',
    'meeting_time': 'Tuesday 3 to 5 PM',
    'location': 'Quadrangle',
    'moderator': 'Coach Gervacio',
    'members': 22
}

Dance = {
    'name': 'Dance Club',
    'description': 'Choreo practice group',
    'meeting_time': 'Wednesday 2 to 4 PM',
    'location': 'Dance Room',
    'moderator': 'Sir Aki',
    'members': 18
}

Arts = {
    'name': 'Arts Club',
    'description': 'Drawing and painting',
    'meeting_time': 'Thursday 1 to 3 PM',
    'location': 'Art Room',
    'moderator': 'Sir Ramos',
    'members': 20
}

Glee_Club = {
    'name': 'Glee Club',
    'description': 'Singing group practice',
    'meeting_time': 'Friday 12 to 2 PM',
    'location': 'Music Room 3',
    'moderator': 'Maam Loyola',
    'members': 30
}

clubs = {
    'Basketball': Basketball,
    'Volleyball': Volleyball,
    'Dance': Dance,
    'Arts': Arts,
    'Glee Club': Glee_Club
}

def show_club(event):
    club_name = document.getElementById('club_select').value
    info = clubs[club_name]

    document.getElementById('output').innerHTML = ""

  
    display(f"Name: {info['name']}", target='output')
    display(f"Description: {info['description']}", target='output')
    display(f"Meeting Time: {info['meeting_time']}", target='output')
    display(f"Location: {info['location']}", target='output')
    display(f"Moderator: {info['moderator']}", target='output')
    display(f"Members: {info['members']}", target='output')
