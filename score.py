from gui import *

import pointer

from staff import *
from templates import *

NameMargin = 10

class KeySigniature:
  Sharps = 1
  Flats = -1
  Natural = 0
  def __init__(self, t):
    self.type = t
    self.notes = []

  @staticmethod
  def natural():
    return KeySigniature(KeySigniature.Natural)

  @staticmethod
  def sharps(count):
    output = KeySigniature(KeySigniature.Sharps)
    current = 3
    for i in range(count):
      output.notes.append(current)
      current += 5
      current %= 8
    return output

class TimeSigniature:
  def __init__(self, count=4, unit=4):
    self.count = count
    self.unit = unit

class Part:
  def __init__(self, score, instrument, name=None):
    self.score = score
    self.instrument = instrument
    if name is None:
      self.name = self.instrument.name
    else:
      self.name = name
    self.staves = [staff(score.measureCount) for staff in instrument.initStaff]
    for staff in self.staves:
      staff.score = score
      staff.part = self

  def draw(self, x, y):
    for i, staff in enumerate(self.staves):
      if self.name:
        textout(2, x - NameMargin - textw(self.name), y + 10, self.name, 0)
      staff.draw(x, y + 32 * i)
    return len(self.staves)

class Score(Component):
  def __init__(self):
    super().__init__()
    self.setSize(320, 240)
    self.key = KeySigniature.natural()
    self.parts = []
    self.timeline = None
    self.pageWidth = 576
    self.pageHeight = 828
    self.topMargin = 72
    self.bottomMargin = 72
    self.leftMargin = 72
    self.rightMargin = 72
    self.xo = 0
    self.yo = 0
    self.nameOffset = 0
    self.measureCount = 4
    self.measureWidths = [64] * self.measureCount
    self.new(template=OrchestraExpanded)

  def new(self, key=None, template=None):
    self.key = key
    self.timeline = Timeline()
    dimgrob(2, 576, 828, 0xffffff)
    self.parts = []
    if template:
      for instrument in template.instruments:
        self.parts.append(Part(self, instrument()))
    self.parts[0].staves[0].measures[0].insert(0, Note(21, 2))
    self.fullDraw()

  def updateTimeline(self):
    self.timeline.items = []
    for part in self.parts:
      pass

  def staffStart(self):
    return self.leftMargin + self.nameOffset

  def drawBarline(self, index, x=None):
    _x = self.staffStart() + sum(self.measureWidths[:index + 1]) if x is None else x
    line(2, _x, self.topMargin + Staff.spacePos(4), _x, grobh(2), 0)

  def drawMeasure(self, index, x=None):
    if x is None:
      x = sum(self.measureWidths[:index])
    width = 64
    for part in self.parts:
      for staff in part.staves:
        staff.measures[index].width = max(width, staff.measures[index].minWidth())
    self.measureWidths[index] = width
    staffcount = 0
    for part in self.parts:
      for staff in part.staves:
        staff.measures[index].draw(self.staffStart() + x, self.topMargin + 32 * staffcount)
        staffcount += 1
    self.drawBarline(index)

  def fullDraw(self):
    self.nameOffset = max([textw(part.name) for part in self.parts])
    if self.nameOffset:
      self.nameOffset += NameMargin
    staffcount = 0
    for part in self.parts:
      staffcount += part.draw(self.staffStart(), self.topMargin + 32 * staffcount)
    self.drawBarline(-1)
    position = 0
    for i in range(self.measureCount):
      #self.drawBarline(i)
      self.drawMeasure(i, x=position)
      position += self.measureWidths[i]

  def update(self):
    super().update()
    self.xo = clamp(self.xo + pointer.dx, 0, grobw(2) - self.w)
    self.yo += pointer.dy

  def draw(self):
    super().draw()
    blit(1, self.x - self.xo, self.y - self.yo, 2)