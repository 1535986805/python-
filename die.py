from random import randint

class Die:
    '''表示一个骰子的类'''

    def __init__(self,num_side=6):
        self.num_side = num_side

    def roll(self):
        '''返回随机值'''
        return randint(1,self.num_side)
