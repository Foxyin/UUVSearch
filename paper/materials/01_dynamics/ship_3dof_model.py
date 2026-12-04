# -*- coding: utf-8 -*-
"""动力定位船 (Northern Clipper) 三自由度运动模型 + 风浪流环境载荷

坐标与符号约定 (Fossen):
    eta = [x, y, psi]^T   北东坐标系位置 / 艏向 (m, m, rad)
    nu  = [u, v, r]^T     船体坐标系速度 (m/s, m/s, rad/s)
    tau = [X, Y, N]^T     船体坐标系广义推力 (N, N, N*m)

    eta_dot = R(psi) nu
    M nu_dot + C(nu) nu + D(nu - nu_c) = tau + tau_wind + tau_wave

低速动力定位工况下科氏项量级很小，仿真中保留 C(nu) 以保持模型完整。
"""
import numpy as np
from scipy.linalg import expm

# ---------------------------------------------------------------- 船体参数
# Northern Clipper 供给船 (Fossen & Strand 1999; Fossen 2021, 表 B.1)
M = np.array([[5.3122e6, 0.0, 0.0],
              [0.0, 8.2831e6, 0.0],
              [0.0, 0.0, 3.7454e9]])
D = np.array([[5.0242e4, 0.0, 0.0],
              [0.0, 2.7229e5, -4.3933e6],
              [0.0, -4.3933e6, 4.1894e8]])
MASS = 4.591e6          # 排水量 kg
LPP = 76.2              # 垂线间长 m
BEAM = 18.8             # 型宽 m
DRAFT = 6.25            # 吃水 m

# 环境参数
RHO_A = 1.225           # 空气密度
RHO_W = 1025.0          # 海水密度
A_FRONT = 250.0         # 水线以上正投影面积 m^2
A_LAT = 700.0           # 侧投影面积 m^2


def Rm(psi):
    c, s = np.cos(psi), np.sin(psi)
    return np.array([[c, -s, 0.0],
                     [s, c, 0.0],
                     [0.0, 0.0, 1.0]])


def Cm(nu):
    """刚体科氏/向心矩阵 (xg=0)"""
    u, v, r = nu
    return np.array([[0.0, 0.0, -MASS * v],
                     [0.0, 0.0, MASS * u],
                     [MASS * v, -MASS * u, 0.0]])


def f_plant(x, tau, env, Mx=None, Dx=None):
    """连续时间被控对象: x = [eta; nu]; Mx/Dx 用于参数摄动"""
    eta, nu = x[:3], x[3:]
    psi = eta[2]
    Mx = M if Mx is None else Mx
    Dx = D if Dx is None else Dx
    tau_env = env['tau_env'](eta, nu)
    tau_d = np.asarray(env.get('tau_dist', np.zeros(3)), dtype=float)
    nu_c = env['nu_c'](psi)                       # 船体系海流速度
    acc = np.linalg.solve(Mx, tau + tau_env + tau_d - Cm(nu) @ nu - Dx @ (nu - nu_c))
    return np.concatenate([Rm(psi) @ nu, acc])


def rk4(x, tau, env, dt, nsub=5, Mx=None, Dx=None):
    h = dt / nsub
    for _ in range(nsub):
        k1 = f_plant(x, tau, env, Mx, Dx)
        k2 = f_plant(x + 0.5 * h * k1, tau, env, Mx, Dx)
        k3 = f_plant(x + 0.5 * h * k2, tau, env, Mx, Dx)
        k4 = f_plant(x + h * k3, tau, env, Mx, Dx)
        x = x + h / 6.0 * (k1 + 2 * k2 + 2 * k3 + k4)
    return x


# ------------------------------------------------------------ 环境载荷
class Environment:
    """风 + 波浪二阶慢漂力 + 海流

    风: 平均风 + 阵风(一阶低通), 投影面积法计算风压力
    浪: JONSWAP 谱等效的平均二阶漂力 + 低通滤波的慢变分量
    流: 常值流速, 通过相对速度阻尼 D(nu - nu_c) 产生常值偏置力
    """

    def __init__(self, seed=2026, wind_speed=10.0, wind_dir=200.0,
                 cur_speed=0.6, cur_dir=40.0, hs=3.0, tp=8.0,
                 wave_dir=210.0, gust_std=0.9, drift_scale=1.0):
        self.rng = np.random.default_rng(seed)
        self.Vw = wind_speed
        self.beta_w = np.deg2rad(wind_dir)     # 风的来向(北东系, 由该方向吹来)
        self.Vc = cur_speed
        self.beta_c = np.deg2rad(cur_dir)
        self.hs = hs
        self.tp = tp
        self.beta_wv = np.deg2rad(wave_dir)
        self.gust = 0.0
        self.drift_slow = np.zeros(3)
        self.gust_std = gust_std              # 阵风强度 (0 = 常值风)
        self.drift_scale = drift_scale        # 慢漂力强度 (0 = 定常漂力)
        # 慢漂力标准差 (按 5% 平均漂力取)
        self._drift_mean = self._mean_drift()
        self._drift_sig = drift_scale * (0.15 * np.abs(self._drift_mean)
                                         + np.array([2e3, 2e3, 2e5]))
        self.tau_env = self._tau_env
        self.nu_c = self._nu_c

    def _mean_drift(self):
        """平均二阶波浪漂力 (简化工程估算)"""
        k = 0.5 * RHO_W * 9.81 * BEAM * (self.hs / 2.0) ** 2
        cx = -0.12 * np.cos(self.beta_wv)
        cy = -0.10 * np.sin(self.beta_wv)   # 沿波浪传播方向, beta_wv 为来向
        cn = 0.004 * np.sin(2 * self.beta_wv) * LPP
        return k * np.array([cx, cy * LPP / LPP, cn])

    def _nu_c(self, psi):
        """船体系海流速度"""
        vc = np.array([self.Vc * np.cos(self.beta_c), self.Vc * np.sin(self.beta_c), 0.0])
        return Rm(psi).T @ vc

    def step(self, dt, eta, nu):
        """推进环境状态 (阵风、慢漂力) 一步"""
        # 阵风: Ornstein-Uhlenbeck
        self.gust += (-self.gust / 12.0) * dt + \
            self.gust_std * np.sqrt(dt) * self.rng.standard_normal()
        # 慢漂力: 低通滤波白噪声
        self.drift_slow += (-self.drift_slow / 25.0) * dt + \
            self._drift_sig * np.sqrt(2.0 / 25.0) * np.sqrt(dt) * self.rng.standard_normal(3)

    def _tau_env(self, eta, nu):
        psi = eta[2]
        # --- 相对风速 (北东系 -> 船体系)
        V = max(self.Vw + self.gust, 0.0)
        v_w = -V * np.array([np.cos(self.beta_w), np.sin(self.beta_w), 0.0])  # 风速矢量
        v_ship = Rm(psi) @ nu
        v_rw = Rm(psi).T @ (v_w - v_ship)
        U_rw = np.hypot(v_rw[0], v_rw[1])
        gam = np.arctan2(v_rw[1], v_rw[0])
        q = 0.5 * RHO_A * U_rw ** 2
        cx = 0.75 * np.cos(gam)      # 力沿相对风的运动方向(阻力形式)
        cy = 0.85 * np.sin(gam)
        cn = 0.06 * np.sin(2.0 * gam)
        tau_wind = q * np.array([A_FRONT * cx, A_LAT * cy, A_LAT * LPP * cn])
        # --- 波浪: 平均漂力 + 慢变分量 (方向固定在船体上的近似)
        tau_wave = self._drift_mean + self.drift_slow
        return tau_wind + tau_wave


def make_env(**kw):
    return Environment(**kw)


# --------------------------------------------------------- 推力约束
# 2 台主推 (各 400 kN) + 2 台艏侧推 (各 150 kN) + 1 台艉侧推 (100 kN)
U_MAX = np.array([800e3, 400e3, 9.0e6])
U_MIN = -U_MAX
DU_MAX = np.array([120e3, 80e3, 2.0e6])     # 每秒推力变化率上限 (1 s 采样)
DU_MIN = -DU_MAX
