from sys import *
path.append('.')
path.append('../primelibs.hpappdir')

from hpprime import *

import time, kbd, pointer
from gui import *
from screen import *
from mainwindow import *

screen = Screen()
screen.add(MainWindow())

dimgrob(1, 320, 240, 0)

def render():
  """
  fillrect(0, 0, 0, 320, 240, 0xffffff, 0xffffff)
  for i in range(0, 240, 36):
    for j in range(i + 8, i + 27, 4):
      line(0, 0, j, 320, j, 0)
    fillrect(0, 81, i + 11, 4, 2, 0, 0)
    fillrect(0, 80, i + 12, 4, 2, 0, 0)
    line(0, 82, i + 10, 83, i + 10, 0x404040)
    line(0, 81, i + 14, 82, i + 14, 0x404040)
    #line(0, 80, i + 12, 80, i + 13, 0)
    #line(0, 81, i + 11, 81, i + 13, 0)
    #line(0, 82, i + 11, 82, i + 12, 0)
  eval('wait')
  """
  screen.draw()
  blit(0,0,0,1)

def update():
  kbd.update()
  pointer.update()
  screen.update()
  time.update()

kbd.init()
time.init()

"""
[utils.textw('hello world') for _ in range(5000)]
time.update()
print(time.dt)

time.update()
[eval('textsize("' + 'hello world' + '")') for _ in range(5000)]
time.update()
print(time.dt)
"""

while True:
  update()
  render()