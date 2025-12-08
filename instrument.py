from staff import *

class Instrument:
  def __init__(self):
    self.name_EN = ''
    self.name_ES = ''
    self.name_FR = ''
    self.name_IT = ''
    self.name_DE = ''
    self.transpose = 0
    self.initStaff = []
    self.range = ()

  @property
  def name(self):
    return self.name_EN

class GenericTreble(Instrument):
  def __init__(self):
    super().__init__()
    self.initStaff = [Treble]

class Flute(Instrument):
  def __init__(self):
    super().__init__()
    self.name_EN = 'Flute'
    self.name_ES = 'Flauta'
    self.name_FR = 'Flûte'
    self.name_IT = 'Flauto'
    self.name_DE = 'Flöte'
    self.initStaff = [Treble]

class Oboe(Instrument):
  def __init__(self):
    super().__init__()
    self.name_EN = 'Oboe'
    self.name_ES = 'Oboe'
    self.name_FR = 'Hautbois'
    self.name_IT = 'Oboe'
    self.name_DE = 'Oboe'
    self.initStaff = [Treble]

class Clarinet(Instrument):
  def __init__(self):
    super().__init__()
    self.name_EN = 'Clarinet'
    self.name_ES = 'Clarinete'
    self.name_FR = 'Clarinette'
    self.name_IT = 'Clarinetto'
    self.name_DE = 'Klarinette'
    self.transpose = -2
    self.initStaff = [Treble]

class Bassoon(Instrument):
  def __init__(self):
    super().__init__()
    self.name_EN = 'Bassoon'
    self.name_ES = 'Fagot'
    self.name_FR = 'Basson'
    self.name_IT = 'Faggotto'
    self.name_DE = 'Faggott'
    self.initStaff = [Bass]

class Horn(Instrument):
  def __init__(self):
    super().__init__()
    self.name_EN = 'Horn'
    self.name_ES = 'Corno'
    self.name_FR = 'Cor'
    self.name_IT = 'Corno'
    self.name_DE = 'Hörn'
    self.transpose = -7
    self.initStaff = [Treble]

class Horns(Instrument):
  def __init__(self):
    super().__init__()
    self.name_EN = 'Horns'
    self.name_ES = 'Cornos'
    self.name_FR = 'Cors'
    self.name_IT = 'Corni'
    self.name_DE = 'Hörner'
    self.transpose = -7
    self.initStaff = [Treble]

class Trumpet(Instrument):
  def __init__(self):
    super().__init__()
    self.name_EN = 'Trumpet'
    self.name_ES = 'Trompeta'
    self.name_FR = 'Trompette'
    self.name_IT = 'Tromba'
    self.name_DE = 'Trompete'
    self.transpose = -2
    self.initStaff = [Treble]

class Trombone(Instrument):
  def __init__(self):
    super().__init__()
    self.name_EN = 'Trombone'
    self.name_ES = 'Trombón'
    self.name_FR = 'Trombone'
    self.name_IT = 'Trombone'
    self.name_DE = 'Posaune'
    self.initStaff = [Bass]

class BassTrombone(Instrument):
  def __init__(self):
    super().__init__()
    self.name_EN = 'Bass Trombone'
    self.name_ES = 'Trombón Bajo'
    self.name_FR = 'Trombone'
    self.name_IT = 'Trombone'
    self.name_DE = 'Baßposaune'
    self.initStaff = [Bass]

class Tuba(Instrument):
  def __init__(self):
    super().__init__()
    self.name_EN = 'Tuba'
    self.name_ES = 'Tuba'
    self.name_FR = 'Tuba'
    self.name_IT = 'Tuba'
    self.name_DE = 'Tuba'
    self.initStaff = [Bass]

class Violin(Instrument):
  def __init__(self):
    super().__init__()
    self.name_EN = 'Violin'
    self.name_ES = 'Violín'
    self.name_FR = 'Viol'
    self.name_IT = 'Violine'
    self.name_DE = 'Violin'
    self.initStaff = [Treble]

class Violins(Instrument):
  def __init__(self):
    super().__init__()
    self.name_EN = 'Violins'
    self.name_ES = 'Violínes'
    self.name_FR = 'Violes'
    self.name_IT = 'Violini'
    self.name_DE = 'Violines'
    self.initStaff = [Treble]