from pygame import mixer
import time

init_water = time.time()
init_exercise = time.time()
init_eyes = time.time()

water_time = 5
exercise_time = 20
eyes_time = 40


def alarm_onloop(file, stopper):
    mixer.init()
    mixer.music.load(file)
    mixer.music.play()
    while True:
        a = input()
        if a == stopper:
            mixer.music.stop()
            break


def log_table(msg):
    with open("mylogs.txt", "a") as f:
        f.write(f"{msg} at {time.ctime()}\n")


while True:
    if time.time() - init_water > water_time:
        print("This is time for some water")
        print("Please enter done to stop the alarm")
        alarm_onloop("wake_up.mp3", "done")
        log_table("Drank water at")
        init_water = time.time()
    if time.time() - init_exercise > exercise_time:
        print("This is time for some exercise")
        print("Please enter done to stop the alarm")
        alarm_onloop("wake_up.mp3", "done")
        log_table("Done exercise at")
        init_exercise = time.time()
    if time.time() - init_eyes > eyes_time:
        print("This is time for some sightseeing")
        print("Please enter done to stop the alarm")
        alarm_onloop("wake_up.mp3", "done")
        log_table("Checked eyes at")
        init_eyes = time.time()
