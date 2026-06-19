from scipy import constants#导入包
print(dir(constants))#查看所有常量分类
#1.1数学常量
print("圆周率:", constants.pi)          # 3.141592653589793
print("黄金比例:", constants.golden)   # 1.618033988749895
print("自然对数底数e:", constants.e)   # 2.718281828459045
#1.2物理常量
print("光速 (真空):", constants.c)             # 299792458.0 m/s
print("普朗克常数:", constants.h)             # 6.62607015e-34 J·s
print("引力常数:", constants.G)               # 6.67430e-11 m^3/kg/s^2
print("阿伏伽德罗常数:", constants.N_A)       # 6.02214076e23 mol^-1
#电磁学
print("电子电荷:", constants.e)               # 1.602176634e-19 C
print("真空磁导率:", constants.mu_0)         # 1.25663706212e-06 N/A^2
print("真空介电常数:", constants.epsilon_0)   # 8.8541878128e-12 F/m
#热力学
print("玻尔兹曼常数:", constants.k)           # 1.380649e-23 J/K
print("斯特藩-玻尔兹曼常数:", constants.sigma) # 5.670374419e-08 W/m^2/K^4
print("理想气体常数:", constants.R)           # 8.314462618 J/mol/K
#1.3化学常量
print("原子质量单位 (u):", constants.u)       # 1.66053906660e-27 kg
print("标准大气压:", constants.atm)           # 101325.0 Pa
#单位换算
print("1英寸转米:", constants.inch)          # 0.0254
print("1磅转千克:", constants.lb)            # 0.453592369776
print("1电子伏特转焦耳:", constants.eV)      # 1.602176634e-19
#查找常量
#dir(constants)返回模块中的所有名称 name.lower()转换为小写
print([name for name in dir(constants) if "mass" in name.lower()])#查询含mass的名称
#查看常量单位
print(constants.physical_constants["electron mass"])
#查看所有物理常量，scipy包括五百多种
print(constants.physical_constants)
#计算电能
#电子静能E=m_e*c^2
m_e=constants.electron_mass#9.1093837015e-31 kg
E=m_e*constants.c**2
print(f"电子静能:{E:.2e}J")
#单位换算
#将10 电子伏特(eV)转换为焦耳(J)
energy_ev=10
energy_joule =energy_ev*constants.eV
print(f"{energy_ev}eV={energy_joule:.2e}J")
