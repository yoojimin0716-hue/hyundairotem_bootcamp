# Gymnasium 환경 사용 
# : 강화학습 에이전트를 훈련하고 알고리즘을 비교, 검증 하기 위한 파이썬 표준 환경 라이브러리로, 기존 openAI GYM을 이어받아 Farma Foundation이 관리합니다. 
# 이전 소스와 달리 에이전트를 이동하는 실습 
# pip install Gymnasium
import math 
import numpy as np 
import gymnasium as gym 
from gymnasium import spaces
import matplotlib.pyplot as plt

# ---------- 환경/에이전트 설정 ----------

# 시뮬레이션 세계 즉, LiDAR 센서가 탐지하는 2D 환경의 공간 경계(지도 크기)를 설정.
WORLD_W, WORLD_H = 20.0, 15.0  # 세계 크기 (가로 20, 세로 15)

WALL_THICK = 0.5  # 벽 두께(단순히 경계 밖이면 충돌로 처리). 경계판정이나 시각화 개선 시 활용 가능한 변수

# 원형 장애물 (중심 x, 중심 y, 반지름 r)
OBSTACLES = [
    
    (6.0, 4.0, 1.0),    # (6,4) 위치 반지름 1.0 장애물
    (12.0, 10.0, 1.5),  # (12,10) 위치 반지름 1.5 장애물
    (15.0, 5.0, 1.0),   # (15,5) 위치 반지름 1.0 장애물
]

NUM_RAYS = 32
FOV = np.deg2rad(150)
MAX_RANGE = 8.0
STEP = 0.05

def inside_world(x, y):
    # (x,y)가 세계 경계 안에 있는지 검사
    # (x, y) 좌표가 0 ≤ x ≤ 20, 0 ≤ y ≤ 15 범위 안에 있으면 벽안쪽 그 밖이면 충돌(벽에 부딪힘)으로 처리.
    return (0.0 <= x <= WORLD_W) and (0.0 <= y <= WORLD_H)


def hit_circle(px, py, cx, cy, r):
    # 점(px,py)이 원(cx,cy,r) 안에 있는지 검사 → 충돌 여부
    return (px - cx)**2 + (py - cy)**2 <= r**2


# 에이전트 (x,y,θ)에서 시야각 FOV로 NUM_RAYS개의 광선을 쏴서, 각 레이가 처음 부딪히는 지점까지의 거리를 구함.
# 입력: 시작점(x,y), 바라보는 각 theta, 레이 개수 num_rays, 시야각 fov, 최대거리 max_range, step.
# 출력: dists — 각 레이의 충돌 거리(충돌 없으면 max_range), angles — 각 레이의 절대 각도(rad)
def cast_lidar(
    x, y, theta,
    num_rays=NUM_RAYS,
    fov=FOV,
    max_range=MAX_RANGE,
    step=STEP
):
    # (x,y,theta) 위치에서 num_rays개의 레이를 쏘고, 각 레이의 충돌까지 거리를 반환.
    # 충돌이 없으면 max_range 반환

    start = theta - fov/2  # 첫 번째 레이 시작 각도 (시야의 왼쪽 끝 각도)

    # angles는 start → start+fov까지 균등 분배된 절대각. max(num_rays-1,1)로 1개일 때도 안전.
    # 양 끝 포함 분포(좌/우 끝 모두 레이 존재).
    angles = start + np.arange(num_rays) * (fov / max(num_rays - 1, 1))  # 균등 분배된 레이 각도 배열

    dists = np.full(num_rays, max_range, dtype=float)  # 거리 배열 초기화: 전부 max_range

    for i, ang in enumerate(angles):  # 각 레이에 대해

        dist = 0.0
        hit = False

        while dist < max_range:  # 최대 거리까지 전진

            px = x + np.cos(ang) * dist  # 레이 끝점 X 좌표
            py = y + np.sin(ang) * dist  # 레이 끝점 Y 좌표

            # 현재 레이 각도 ang로, dist를 step만큼 증가시키며 끝점 (px,py) 이동.

            if not inside_world(px, py):  # 벽 충돌 체크. 월드 밖 → 벽에 부딪힘
                hit = True  # 경계 밖이면 벽에 충돌로 처리하고 종료.
                break

            for (cx, cy, r) in OBSTACLES:  # 모든 원형 장애물 검사

                if hit_circle(px, py, cx, cy, r):
                    hit = True  # 하나라도 원 내부에 들어가면 충돌.
                    break

            if hit:  # 충돌이면 종료
                break

            dist += step  # 충돌 없으면 한 걸음 전진

        dists[i] = min(dist, max_range)  # 충돌 거리 기록 (없으면 max_range)

    return dists, angles  # 레이별 거리와 각도(절대각) 반환.


# Gymnasium 환경 정의 
class SimpleLidarEnv(gym.Env):
    # 관측 : Lidar 거리 벡터, 행동 : 좌회전 : 0, 직진 : 1 
    def __init__(self,render_mode='human'):
        super().__init__()
        self.render_mode = render_mode
        self.action_space = spaces.Discrete(3)
        self.observation_space = spaces.Box(
            low = 0.0, high=MAX_RANGE, shape=(NUM_RAYS,), dtype = np.float32)
        
        self.v = 0.25
        self.steer_delta = np.deg2rad(8)
        self.goal = np.array([10.0,12.0], dtype=np.float32)
        self.goal_radius = 0.6
        self.max_steps = 400 

        self.fig, self.ax =None,None # 렌더링용 
        self._state = None 
        self._prev_goal_dist = None
        self.step=0

    def _get_obs(self):
        x,y, th = self._state
        obs, _ = cast_lidar(x,y,th)
        return obs.astype(np.float32)

    def _get_info(self):
        x,y,_ = self._state
        d = np.linalg.norm(np.array([x,y]) - self.goal)
        return {'goal_dist':float(d),'steps':self.step}

    def _collision(self):
        x,y,_ = self._state 
        if not inside_world: 
            return True 
        for (cx,cy) in OBSTACLES: 
            if hit_circle(x,y,cx,cy,r + 0.25):
                return True

        return False

    def reset(self, seed = None, options = None):
        super().reset(seed=seed)
        self._state = np.array([2.0,2.0,np.deg2rad(30.0)], dtype=np.float32)
        self.step=0
        self._prev_goal_dist = np.linalg.norm(self._state[:2] - self.goal)
        obs = self._get_obs()
        info = self._get_info()
        return obs,info

    def step(self, action):
        self._step += 1 
        x,y,th = self._state
        # 행동 적용 
        if action == 0 : th += self.steer_delta  # 각도 증가 (좌회전)
        elif 
