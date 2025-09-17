#!/usr/bin/env python3

class Dog():
    def __init__(self, a, s, c, e):
        self.age = a
        self.size = s
        self.color = c
        self.engergy = e
    def walk(self,step):
        self.engergy = self.engergy-step
    def eat(self,unit):
        self.engergy = self.engergy+unit