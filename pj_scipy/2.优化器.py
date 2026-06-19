#无约束最小化
from scipy.optimize import minimize
import numpy as np
#定义目标方程
def rosen(x):
    return sum(100.0*(x[1:]-(x[:-1])**2)**2+(1-x[:-1])**2)
#初始预测5维度优化
x0=np.array([1.3,0.7,0.8,1.9,1.2])
#使用BFGS算法求解 'Nelder-Mead'：单纯形法（无需梯度）
#'CG'：共轭梯度法 'L-BFGS-B'：边界约束优化
result=minimize(rosen,x0,method="BFGS")#BFGS拟牛顿法（默认）
print("最优解:",result.x,"函数值：",result.fun)#最优解

#约束最小化
from scipy.optimize import Bounds,LinearConstraint
#初始预测2维度优化
x1=np.array([0.5,0.7])
# 定义约束
bounds = Bounds([0, -0.5], [1.0, 2.0])  # x1∈[0,1], x2∈[-0.5,2]
linear_constraint = LinearConstraint([[1, 2], [2, 1]], [-np.inf, 1], [1, 1])
result2 = minimize(rosen, x1, method='trust-constr',bounds=bounds, constraints=linear_constraint)
print("约束优化最优解:",result2.x,"约束优化函数值：",result2.fun,"约束优化是否收敛：",result2.success)

#曲线拟合
from scipy.optimize import curve_fit
#定义拟合函数
def func(x,a,b,c):
    return a*np.exp(-b*x)+c
#生成带噪声的数据
x_data=np.linspace(0,4,50)
y=func(x_data,2.5,1.3,0.5)
y_data=y+0.2*np.random.normal(size=len(x_data))
#拟合参数
popt,pcov=curve_fit(func,x_data,y_data)
print("最优参数:",popt)#输出[2.5,1.3,0.5]附近的值

#方程求根
from scipy.optimize import root
#x+2y=1 3x+4y=0
def equatinos(vars):
    x,y=vars
    return [x+2*y-1,3*x+4*y]
sol=root(equatinos,x0=[0,0])
print(sol.x)#输出解

#全局优化
#差分进化算法
from scipy.optimize import differential_evolution
bounds=[[0,2],[0,2]]#参数范围
result3=differential_evolution(rosen,bounds)
print(result3.x)
#盆地跳跃法
from scipy.optimize import basinhopping
result4=basinhopping(rosen,x0,niter=100)
print(result4.x)#非常接近1