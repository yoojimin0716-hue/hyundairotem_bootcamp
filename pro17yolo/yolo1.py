# YOLO(you only look once) 는 이미지나 영상속 물체의 위치와 종류를 실시간으로 탐지하는 
# 대표 딥러닝 객체 탐지 모델입니다. 
# 핵심 특징 : 
# 1) 단일 단계 처리 : 신경망에 한 번만 통과시켜 위치(Bounding box)와 클래스(class)를 동시에 예측합니다.
# 2) 빠른 추론 속도 : 객체 분할(Segmentation), 포즈 추정, 이미지 분류, 회전 객체 탐지 등 다양한 컴퓨터 비전 작업으로 넓어졌습니다. 

# 작동 원리 요약 
# 1. 입력 이미지를 격(Grid) 형태로 나눕니다. 
# 2. 각 격자 셀이 물체의 중심 위치, 경계 상자 좌표, 신뢰도, 클래스 확률을 예측합니다. 
# 3. 겹치는 박스 중 중복을 걸러내는 과정(NMS 등)을 거쳐 최종 탐지 결과를 만듭니다. 

import os 
os.environ['KMP_DUPLICATE_LIB_OK'] = 'True'

# pip install ultralytics
# pip install ultralytics opencv-python

import ultralytics
ultralytics.checks()

from ultralytics import YOLO
model = YOLO("yolo11n.pt")  # load a pretrained model (recommended for training) --> 나노 버전이라 가벼움 
print(model.names, len(model.names))  # class names, number of classes

# COCO Dataset 사용 
# 컴퓨터 비전 모델의 학습과 성능 평가에 널리 쓰이는 대규모 이미지 데이터셋입니다. 

# • 규모: 총 약 33만 장의 이미지로 구성되며, 이 중 약 20만 장에 어노테이션이 제공됩니다.
# • 클래스: 사람, 자동차, 동물, 가구, 스포츠 용품 등 일상 속 80개 객체 범주를 다룹니다.
# • 지원 작업: 객체 탐지(Object Detection), 인스턴스 세그멘테이션(Instance Segmentation), 키포인트 탐지(Keypoint Detection), 이미지 캡셔닝(Captioning) 등에 활용됩니다.
# • 평가 지표: 평균 정밀도(mAP)와 평균 재현율(AR) 같은 표준 지표를 사용해 모델 성능을 비교하기 좋습니다

# -----------------------------------------------------------------------------------------------------------------------------
# 모델 성능 지표 
# IOU 계산 코드 : torchivision.ops.box_iou(boxes1, boxes2) 함수를 사용하면 간단하게 계산할 수 있다. 
# 실제 정답 Bounding box(직접 지정해야 함) : 좌표 형식 : x1, y1, x2, y2

print()
# 이미지 읽기
from PIL import Image
import matplotlib.pyplot as plt
import koreanize_matplotlib
import sys 
import torch

image_path = "./yolo_imgs/dog.jpg"

try:
    image = Image.open(image_path)
    plt.imshow(image)
    plt.axis('off')
    plt.title('이미지보기')
    plt.show()

except Exception as e:
    print(f"이미지를 열 수 없습니다: {e}")
    sys.exit()

# 욜로 모델을 이용하여 객체 탐지 
import cv2
import numpy as np
try:
    # results = model(image)
    results = model(image, conf=0.25)
    print('results : ', results[0].orig_shape)

except Exception as e:
    print(f"YOLO 모델을 실행할 수 없습니다: {e}")
    sys.exit()

# Pillow 이미지를 배열로 변환

image = np.array(image)
print('image shape : ', image.shape)
print('image[:5,:5]의 픽셀값 : ', image[:5,:5])
print('image[0,0]의 픽셀값 : ', image[0,0])

# 이미지 영역 자르기 
cropped = image[:100,:100]
print('cropped : ',cropped)
plt.imshow(cropped)
plt.axis('off')
plt.show()

print()


# 참고 : 모델 성능 지표 알아보기 
# IOU 계산 코드 : torchvision.ops.box_iou() 함수를 사용하면 간단하게 계산 할 수있다. 
# 실제 정답 : Bounding box(직접 지정해야 함) : 좌표 형식 : x1, y1, x2, y2

from torchvision.ops import box_iou
true_boxes = torch.tensor([[50, 40, 400, 350],])  # 실제 정답 Bounding box
pred_boxes = results[0].boxes.xyxy.cpu()  # 예측된 Bounding box

iou = box_iou(true_boxes, pred_boxes)
print('IOU(Intersection over Union) : 교집합 영역 / 합집합 영역 :', iou)

print('----------------------------------------------------------------')
# YOLO 모델의 MAP 확인 : MODEL.val()을 이요해 모델 성능 평가 
metrics = model.val(data='coco8.yaml') 
print('Precision : ', metrics.box.mp)
print('Recall : ', metrics.box.mr)
print('mAP50 : ', metrics.box.map50)
print('mAP50-95 : ', metrics.box.map)
print('mAP75 : ', metrics.box.map75)
print('----------------------------------------------------------------')

# 감지된 이미지에 박스 채우기 

image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)  # OpenCV는 BGR 형식을 사용하므로 변환

dog_detected = False

for result in results:
    try:
        for box in result.boxes:    # 감지된 객체들의 바운딩 박스 
            # print(box)
            x1,y1,x2,y2 = map(int, box.xyxy[0])  # 바운딩 박스 좌표 추출
            print(f"바운딩 박스 좌표: ({x1}, {y1}), ({x2}, {y2})")

            label = result.names[int(box.cls[0])]
            print(label)
            print('box.conf[0] : ', box.conf[0])
            confidence = box.conf[0].item() 
            print('confidence : ', confidence)

            if label == 'dog' and confidence > 0.4:
                dog_detected = True


            # 박스 그리기 
            cv2.rectangle(image, (x1, y1), (x2,y2), (0,225,0),2)  # 초록색 박스

            # 클래스, 신뢰도 텍스트 출력 
            cv2.putText(image, f"{label} {confidence:.2f}", (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)




    except Exception as e:
        print(f"결과 처리 중 오류 발생: {e}") 

plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.axis('off')
plt.show()

# 감지 결과 이미지 파일로 저장 
cv2.imwrite('output.jpg', image)
    