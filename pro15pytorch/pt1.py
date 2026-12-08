#%% PyTorch(파이토치)는 파이썬 기반의 오픈소스 딥러닝 및 머신러닝 프레임워크입니다,.

# 핵심 특징
# 동적 계산 그래프(Dynamic Couputational graph): 코드 실행 시점에 계산 그래프를 생성하여 디버깅과 모델 구조 직관적입니다.
# 텐서 및 자동 미분(autograd): GPUI 가속기 연산을 지원하는 다차원 텐서와 역전파를 위한 자동 미분을 제공
# 성능 최적화 및 분산 학습 : torch.compile을 통한 컴파일 최적화와 torch.distributed 기반의 대규모 분산 학습을 지원
# 하드웨어 호환성 : CUDA(NVIDIA GPU), ROCm, MPS 등 다양한 가속환경 지원

# 모듈 설치
# pip install torch torchvision torchaudio
# pip install tensorflow

import torch
import numpy as np

print(torch.__version__)
print("GPU 사용 가능 여부 : ", torch.cuda.is_available())
print("GPU 장치 정보 :", torch.cuda.get_device_name(0) if torch.cuda.is_available() else [])
# PyTorch는 기본적으로 Eage Execution(즉시 실행) 방식으로 동작

print("\nTensor : PyTorch에서 데이터를 담는 기본 자료구조(숫자 데이터 저장용 다차원 배열)")
# ndarray와 유사하나 PyTorch 연산에 사용되도록 만드러진 객체
print(12, type(12))             # 12 <class 'int'>
print(torch.tensor(12))         # tensor(12)
print(torch.tensor([12]))       # tensor([12])
print(torch.tensor([[12]]))     # tensor([[12]])
print(torch.tensor([[12,1]]))   # tensor([[12,  1]])

print("\n Tensor 속성 확인(텐서의 차원 수 확인)")
print(torch.tensor([[1,1]]).dim())
print(torch.tensor([[1,1]]).ndim)
t = torch.tensor([[1,2,3],[4,5,6]], dtype = torch.float32)
print("shape :", t.shape)       # torch.size([2,3])
print("dtype :", t.dtype)       # torch.int64 -> torch.float32
print()
imsi = np.array([1,2])
print(imsi, type(imsi))
imsi[0] = 10
print(imsi)

# pytorch tensor
a =  torch.Tensor([1,2])
print(type(a))      # <class "torch.Tensor">
a[0] = 10
print(a)            # tensor([10,2])

print()
a = torch.tensor([1,2])
b = torch.tensor([3,4])
c = a + b
print(c)
d = torch.tensor([3])
e = c + d
print(e)

print('\npython, numpy, pytorch 간 형 변환 가능')
print(7)
print(torch.tensor(7))
print(torch.tensor(7).item())
print(torch.tensor([1,2]).numpy())

arr = np.array([1,2])
torch_arr = torch.tensor(arr)
print(torch_arr)
print(torch.from_numpy(arr))

print('사칙 연산 가능')
# torch.add()   .subtract()     .multiply()     .divide()
torch_result = torch.add(torch_arr,5)
print(torch_result)

np_result = np.add(torch_result.numpy(),2)
print(np_result)

print()
v1 = torch.tensor(1.0)
print('변경 전 v1  : ', v1,id(v1)) # tensor(1.) 2296011151312
v1.fill_(100)       # 기존 참조값을 갱신       copy_(), add_(), sub_(), numl_(), div_() : in-place 연산
print('변경 후 v1  : ', v1,id(v1)) # tensor(100.) 2296011151312
v1 = 100            # 새로운 객체를 참조 
print('변경 후 v1  : ', v1,id(v1)) # 100 140705202237656

print('--------------')
v1 = torch.tensor(1.0)
print(v1.data_ptr())    # 실제 data 저장 위치 출력
v1.copy_(torch.tensor(123.0))
print(v1.data_ptr())
print('v1 : ',v1)

v2 = torch.ones((2,))
print('v2 : ', v2)
print(v2.data_ptr())
v2.copy_(torch.tensor([30.0,40.0]))
print('v2 : ',v2)
print(v2.data_ptr())

print()
aa = torch.zeros((2,1))
print('aa: ',aa)
aa.copy_(torch.ones(2,1))
print('aa : ', aa)

aa.add(torch.tensor([[2.0],[3.0]]))
print('aa : ', aa)
# sub_(), mul_(), div_() 도 통일 

print('난수 처리 ---')
torch.manual_seed(42)
print(torch.rand(1))

# 균등 분포 
print(torch.empty(2).uniform_(0,1))
print(torch.empty(30000).uniform_(0,1).mean())

# 정규 뷴포 
print(torch.rand(3))
print(torch.rand(30000).uniform_(0,1).mean())
print(torch.normal(mean=0.0,std=1.0,size=(3,)))
print(torch.normal(mean=0.0,std=1.0,size=[30000]).mean())

print()
# GPU 텐서와 numpy 배열에서 알아둘 점 : 
# Pytorch GPU 텐서는 GPU 연산과 자동 미분 (Autograd)을 지원 하지만, 
# NUMPY 배열은 CPU 연산만 지원하므로 장치간 변환과 메모리 공유 동작에 주의

if torch.cuda.is_available():
    gpu_tensor =  torch.tensor([1,2,3], device = 'cuda')   # GPU에서 텐서 생성 
    np_from_gpu = gpu_tensor.cpu().numpy()  # GPU 텐서를 cpu로 이동후 numpy 배열로 변환 

    print(f'gpu 텐서 -> 넘파이 배열로 변환 : {np_from_gpu}')

else:
    print('cuda 지원 안함')