from js import document

def calculate_average(event=None):
    quiz1 = document.querySelector("#score1").value #gets the numerical input of what ever was placed in the input of score1
    quiz2 = document.querySelector("#score2").value #likewise
    avg = (float(quiz1) + float(quiz2)) / 2 #are added together then divided by 2, its quotient is then compared to the passed (passed)
    passed = avg >= 75 #if the avg is equal or greater at 75, then we have passed! genius!
    #In short, the score1 and score2 from lines 4 and 5 are added here before being divided by 2 to get the average.

    if 74 < avg < 100:
        document.querySelector("#result").innerHTML = f"Average: <b>{avg:.1f}</b><br>Passed? Yes twin 🥹"
    elif 0 < avg <75:
        document.querySelector("#result").innerHTML = f"Average: <b>{avg:.1f}</b><br>Passed? HELL NAH!"
    elif avg == 0:
        document.querySelector("#result").innerHTML = f"Average: <b>{avg:.1f}</b><br>Passed? BOIII!!!"
    elif avg == 100:
        document.querySelector("#result").innerHTML = f"Average: <b>{avg:.1f}</b><br>Passed? HELL YEA! 🥹"
    else:
        document.querySelector("#result").innerText = "Please enter both scores!"