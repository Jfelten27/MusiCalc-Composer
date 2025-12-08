from gui import *

from score import *

class MainWindow(Frame):
  def __init__(self):
    super().__init__()
    self.type = 'main'
    self.score = Score()
    self.add(self.score)
