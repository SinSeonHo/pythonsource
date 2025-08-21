import cv2
import numpy as np
from tkinter import *
from PIL import Image
from PIL import ImageTk
from tkinter import filedialog


model_name = "./opencv/res10_300x300_ssd_iter_140000.caffemodel"
prototxt_name = "./opencv/deploy.prototxt.txt"
min_confidence = 0.5
file_name = "./opencv/data/marathon_01.jpg"


def selectFile():
    file_name = filedialog.askopenfilename(
        initialdir="./data",
        title="Select File",
        filetypes=(("jpeg files", "*.jpg"), ("all files", ".")),
    )
    read_image = cv2.imread(filename=file_name)
    image = cv2.cvtColor(read_image, cv2.COLOR_BGR2RGB)
    image = Image.formarray(image)
    (height, width) = read_image.shape[:2]
    detectAndDisplay(read_image, width, height)


def detectAndDisplay(frame, w, h):
    # 이미지 전처리
    model = cv2.dnn.readNetFromCaffe(prototxt=prototxt_name, caffeModel=model_name)

    # 모델크기에 맞춰 이미지 크기 재지정
    # (104.0,177.0,123.0) : BGR 채널별 평균값을 빼서 정규화(모델에서 사용한 평균값)
    blob = cv2.dnn.blobFromImage(
        cv2.resize(frame, (300, 300)), 1.0, (300, 300), (104.0, 177.0, 123.0)
    )

    # 모델에 blob 값 입력
    model.setInput(blob)

    # 얼굴 위치 예측결과 추출
    detections = model.forward()

    # 검출된 얼굴들 순회하기
    for i in range(0, detections.shape[2]):
        confidence = detections[0, 0, i, 2]

        if confidence > min_confidence:
            box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
            (startX, startY, endX, endY) = box.astype("int")

            print(confidence, startX, startY, endX, endY)

            text = "{:.2f}%".format(confidence * 100)
            y = startY - 10 if startY - 10 > 10 else startY + 10

            cv2.rectangle(frame, (startX, startY), (endX, endY), (0, 255, 0), 2)

            cv2.putText(
                frame, text, (startX, y), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1
            )

        image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        image = Image.fromarray(image)
        imgtk = ImageTk.PhotoImage(image=image)
        detection.image = imgtk
        detection.config(image=imgtk)


main = Tk()
main.title("DNN Deep Learning")
main.geometry()

read_image = cv2.imread(file_name)
image = cv2.cvtColor(read_image, cv2.COLOR_BGR2RGB)
image = Image.fromarray(image)
imgtk = ImageTk.PhotoImage(image=image)
(height, width) = read_image.shape[:2]

label = Label(main, text="DNN Deep Learning")
label.config(font=("Courier", 18))
label.grid(row=0, column=0, columnspan=4)
sizeLabel = Label(main, text="Min confidence : ")
sizeLabel.grid(row=1, column=0)
sizeVal = IntVar(value=min_confidence)
sizeSpin = Spinbox(
    main, textvariable=sizeVal, from_=0, to=1, increment=0.05, justify=RIGHT
)
sizeSpin.grid(row=1, column=1)

Button(main, text="File Select", height=2, command=lambda: selectFile()).grid(
    row=1, column=1, sticky=(W, E)
)
detection = Label(main, image=imgtk)
detection.grid(row=2, column=0, columnspan=4)
detectAndDisplay(read_image, width, height)

main.mainloop()
