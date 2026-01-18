import cv2
import time
import datetime
#Accesses the camera and displays the audience the number is the amount of devices, 0 being one device ect...
cap = cv2.VideoCapture(0)

#implementing the software trained by a company to detect the faces of people
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
#implementing the software trained by a company to detect the bodies of people
body_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_fullbody.xml")

#Activates the recording feature when it detects movement
detection = False
detection_stopped_time = None
timer_started = False
#The amount of seconds the camera runs for after detecting movement
SECONDS_TO_RECORD_AFTER_DETECTION = 20

#Sizing for the frames
frame_size = (int(cap.get(3)), int(cap.get(4)))
#Condenses the recording into a 4 character file
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
#The while loop set up to run the program when the boolean is True
while True:
    #code to run all the frames for the video
    _, frame = cap.read()
    #converts the frames to a grayscale image for the software to detect the faces and bodies of people in the frames
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    #Accuracy for the frames "1", speed for the frames "3", 5 = minimum number of nabors (the minimum number of faces it detects) (higher less number of faces it detects) (lower, more number of faces it detects)
    #The scaling for the detection of faces
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)
    #The scaling for the detection of bodies
    bodies = face_cascade.detectMultiScale(gray, 1.3, 5)
    #Starts recording when it detects the movement of bodies and/or faces
    if len(faces) + len(bodies) > 0:
        #if detection = False, nothing, if it equals True start recording
        if detection: 
             timer_started = False
        else:
            detection = True
            #Displays the curren time in days, months, years, hours, minutes and seconds
            current_time = datetime.datetime.now().strftime("%d-%m-%Y-%H-%M-%S")
            #fourcc = four character code, 20 = frame rate, frame_size = framesize of the video device. f string cleans up old string addition to make life simpler
            out = cv2.VideoWriter(
                f"{current_time}.mp4", fourcc, 12, frame_size)
            print("Started Recording")
    #ends the video recording
    elif  detection:
        if timer_started:
            if time.time() - detection_stopped_time >= SECONDS_TO_RECORD_AFTER_DETECTION:
                detection = False
                timer_started = False
                out.release()
                print ('End recording')
        else:
            timer_started = True
            detection_stopped_time = time.time()

    if detection:
        out.write(frame)

    #x is the horizontal measurement of where the image is. y is the vertical measurement of where the image is. Width is the horizontal measurement of size of the image. Length is the vertical measurement of the size of the image.
    #(255, 0, 0) is in BGR, not RBG. The final 3 is the line thickness in pixels. (3pixels thick.)
    #for(x, y, width, height) in faces:
        # cv2.rectangle(frame, (x, y), (x + width, y +height), (255,0,0), 3)

    #The display the viewing window where the video will be presented in with the title "Found Footage"
    cv2.imshow("Found Footage", frame)

    #Code made to quit the program if required
    if cv2.waitKey(1) == ord('q'):
        break

#Saves the video in the folder where the python file is
out.release()
#releases the code from the host device for a device transition aka disconnects it from your device for another device to use the code and run the cameras
cap.release()
#Destroys the viewing window that is displaying the camera footage
cv2.destroyAllWindows()
