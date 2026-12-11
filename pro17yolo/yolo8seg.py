# YOLO 세그멘테이션을 사용한 픽셀 단위 객체 분할 방법을 학습합니다. 
# YOLO 세그멘테이션은 이미지나 영상에서 객체를 찾아 사각형 박스(바운딩 박스)로
# 표시하는데 그치지않고, 객체별 정확한 윤곽선과 픽셀영역(마스크)까지 
# 분리해내는 인스턴스 세그멘트이션 ( Instance Segmentation )기능 

# 세그멘테이션 장점 
# 정확한 경계 : 픽셀 단위 객체 영역 
# 면적 계산 : 실제 객체 크기 측정 
# 겹침 처리 : 여러 객체 구분 
# 정밀 제어 : 로봇 그리핑 최적화 

import os, cv2, numpy as np 
from ultralytics import YOLO 

IMG_PATH = 'yolo_imgs/image1.jpg'
OUT_DIR = 'seg_min_out'
os.makedirs(OUT_DIR,exist_ok=True)

im = cv2.imread(IMG_PATH)
assert im is not None, f'이미지 읽기 실패 : {IMG_PATH}'

H, W = im.shape[:2] # 원본 이미지 높이, 너비 
print(H, W)

# YOLO 세그멘테이션 모델 
model = YOLO('yolo11n-seg.pt')
res = model(im)[0]
imsi = res 
# print('참지 박스 정보 : ',imsi.box)
# print('세그멘테이션 마스크 정보 : ', imsi.masks)

cv2.imwrite(os.path.join(OUT_DIR,'00_anno.jpg'),res.plot())
# res.plot() : 원본 이미지 위에 바운딩박스, 클래스명, 신뢰도, 마스크를 한번에 그려 BRG 이미지를 생성 
#            : 박스와 마스크를 이미지 위에 자동으로 그려준다. 

if res.masks is None or len(res.masks.data) == 0:
    print('마스크가 없음(세그 결과 X)')
    raise SystemExit

m_small = res.masks.data.cpu().numpy()      # 각 객체 마스트를 (N,H,W)크기의 첸서로 변환 
masks = np.stack([
    # 각 인스턴스 마스크를 원본 크기로(H,W)로 리사이즈 후 0/1로 이진화
    cv2.resize(m, (W,H), cv2.INTER_NEAREST) > 0.5 for m in m_small
    # cv2.INTER_NEAREST : 흐림 방지용 보간법 
],axis=0)

# 세그 전단계 : 마스크 프리뷰 
# 모든 인스턴스에 대해 OR 연산
mask_union = (masks.any(axis=0).astype(np.uint8)*255)
cv2.imwrite(os.path.join(OUT_DIR,'01_mask_preview.png'),mask_union)

# 최종 세그멘테이션 작업 : 컬러 오버레이 + 외곽선 
def colorFunc(i):
    return ((37 * i) % 256, (17*i)%256, (91*i)%256)
# 각 채널은 다른 계수를 곱하고 256으로 나눈 나머지를 취하는 방식 

final = im.copy()       # 최종 합성본 캔버스 (원본 복사)
blend = np.zeros_like(im)# 오버레이 색 채우기용 비어있는 캔버스 

for i,m in enumerate(masks):
    blend[m] = colorFunc(i)
    cnts, _ = cv2.findContours(
        (m.astype(np.uint8)*255),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE
    )

    # 원본 이미지 복사본에 외곽선(흰색)만 얹어 경계 시각화 
    cv2.drawContours(final, cnts, -1, (255,255,255),2,cv2.LINE_AA)

# 반투명 합성 : 원본(외곽선 포함) + 컬러 오버레이 
final = cv2.addWeighted(final,1.0,blend,0.45,0.0)
cv2.imwrite(os.path.join(OUT_DIR,'02_final_seg.jpg'), final)

cv2.imshow('final seg',final)
cv2.waitKey(0)
cv2.destroyAllWindows()

