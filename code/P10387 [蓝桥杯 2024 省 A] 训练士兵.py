'''
在蓝桥王国中，有 n 名士兵，这些士兵需要接受一系列特殊的训练，以提升他们的战斗技能。对于第 i 名士兵来说，进行一次训练所需的成本为 p
i
​
  枚金币，而要想成为顶尖战士，他至少需要进行 c
i
​
  次训练。
为了确保训练的高效性，王国推出了一种组团训练的方案。该方案包含每位士兵所需的一次训练，且总共只需支付 S 枚金币（组团训练方案可以多次购买，即士兵可以进行多次组团训练）。
作为训练指挥官，请你计算出最少需要花费多少金币，才能使得所有的士兵都成为顶尖战士？
'''
n,s=map(int,input().split())
cl=[[0,0]]*n
for i in range(n):
    a,b=map(int,input().split())
    cl[i]=[a,b]
cl.sort(key=lambda x:x[1],reverse=True)
cost=0
cnt=0
for i in range(n):
    cost+=cl[i][0]
    if (cost >= s):
        cnt = i
        break
money=0
for i in range(cnt):
    money+=cl[i][0]*(cl[i][1]-cl[cnt][1])
print(s*cl[cnt][1]+money)

