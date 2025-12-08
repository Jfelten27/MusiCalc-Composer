from hpprime import *
from sprites import *

class TimelineItem:
  def __init__(self, duration=2):
    self.duration = duration
    self.master = None
    self.timeline = None

  def __repr__(self):
    return ['Whole', 'Half', 'Quarter'][self.duration]

  def draw(self, x, y):
    pass

class Note(TimelineItem):
  def __init__(self, pitch=21, duration=2):
    super().__init__(duration)
    self.chromaticpitch = 0
    self.diatonicpitch = pitch
    self.modifiers = []

  def __repr__(self):
    return super().__repr__() + ' Note ' + 'CDEFGAB'[self.diatonicpitch % 7] + str(1 + self.diatonicpitch // 7)

  def updateChromatic(self):
    self.chromaticpitch = 12 * (self.diatonicpitch // 8) + ([0, 2, 4, 5, 7, 9, 11][self.diatonicpitch % 8])

  def draw(self, x, y):
    sp = self.master.master.staffPos(self.diatonicpitch)
    if sp >= 30:
      for iy in range(y + 32, y + sp + 2, 4):
        line(2, x - 2, iy, x + 6, iy, 0)
    fillrect(2, x, y + sp, 5, 5, 0xff0000, 0xff0000)

class Rest(TimelineItem):
  def __repr__(self):
    return super().__repr__() + ' rest'

  def draw(self, x, y):
    if self.duration == 0:
      fillrect(2, x, y + Staff.spacePos(3), 5, 3, 0, 0)
    elif self.duration == 1:
      print('half rest drawn')
      fillrect(2, x, y + Staff.spacePos(3) + 2, 5, 3, 0, 0)
    elif self.duration == 2:
      fillrect(2, x, y + Staff.spacePos(4), 5, 17, 255, 255)

class Timeline:
  def __init__(self):
    self.items = [Rest(0)]

  def add(self, index, item):
    self.items[index] = item

  def insert(self, index, item):
    self.items.insert(index, item)

class Measure:
  MinWidth = 64
  def __init__(self):
    self.timeline = Timeline()
    self.width = Measure.MinWidth
    self.empty = True
    self.master = None

  def position(self):
    return self.master.measures.index(self)

  def minWidth(self):
    return max(15 * len(self.timeline.items), Measure.MinWidth) + 20 * (self.position() == 0)

  def insert(self, index: int, item1: TimelineItem):
    self.empty = False
    item1.master = self
    item2 = self.timeline.items[index]
    self.score.updateMeasureWidth(self)
    if item1.duration == item2.duration:
      self.timeline.add(index, item1)
    elif item1.duration > item2.duration:
      item2.duration += 1
      for i in range(item2.duration + 1, item1.duration + 1):
        self.timeline.insert(index, type(item2)(i))
      self.timeline.insert(index, item1)

  def draw(self, x, y):
    if self.empty:
      Rest(0).draw(x - 3 + self.width // 2, y)
    else:
      position = 13 * (1 - bool(self.position()))
      initialPosition = position
      print(self.timeline.items)
      for item in self.timeline.items:
        print(item.duration)
        item.draw(x + position + 4, y)
        position += max(15, (self.width - initialPosition) // len(self.timeline.items))

class Staff:
  def __init__(self, count):
    self.score = None
    self.part = None
    self.measures = [None] * count
    for i in range(count):
      self.add(i, Measure())

  def add(self, index, measure):
    self.measures[index] = measure
    self.measures[index].master = self

  def insert(self, index, measure):
    self.measures.insert(index, None)
    self.add(index, measure)

  def draw(self, x, y):
    for i in range(y + 8, y + 25, 4):
      line(2, x, i, grobw(2), i, 0)

  @staticmethod
  def linePos(n):
    return 26 - 4 * n

  @staticmethod
  def spacePos(n):
    return 24 - 4 * n

  @staticmethod
  def staffPos(pitch):
    return None

class Treble(Staff):
  def draw(self, x, y):
    super().draw(x, y)
    sprites.blit(2, x, y + 4, 'trebleclef')

  @staticmethod
  def staffPos(pitch):
    return 30 - 2 * (pitch - 21)

class Bass(Staff): pass