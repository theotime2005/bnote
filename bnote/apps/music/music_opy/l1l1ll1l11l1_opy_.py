"""
Copyright (c)2021 eurobraille
This software is the proprietary of eurobraille and may not be copied,
distributed, published,or disclosed without express prior written permission.
"""
import mido
from .l1l11l11l1l_opy_ import *
class l1l1ll1l11ll_opy_:
    def __init__ (self, l1ll11l1ll_opy_, l1lllll11ll1_opy_, l1llllll111l_opy_):
        self._1lll11lll_opy_ = l1ll11l1ll_opy_
        self.l1lllll11ll1_opy_ = l1lllll11ll1_opy_
        self.l1llllll111l_opy_ = l1llllll111l_opy_
    def create_file(self, l1l111ll11ll_opy_):
        """structure of a msg_event
for midi program, different instruments sounds : 0 = -1, 1 = track number, 2 = time counter, 3 = 0, 4 = 'program_change', 5 = program number
for volume : 0 = -1, 1 = track number, 2 = time counter, 3 = 0, 4 = 'control_change', 5 = value 0 to 127, 6 = 7
for tempo : 0 = measure number, 1 = track number, 2 = time counter, 3 = 0, 4 = 'set_tempo', 5 = value
for a note on : 0 = measure number, 1 = track number, 2 = time counter, 3 = 2, 4 = 'note_on', 5 = note hight, 6 = lyrics, 7 = velocity volume
for a note off : 0 = measure number, 1 = track number, 2 = time counter, 3 = 1, 4 = 'note_off', 5 = note hight, 6 = '', 7 = velocity
for karaoke : 0 = measure number, 1 = track number, 2 = time counter, 3 = 3, 4 = 'karaoke', 5 = 0, 6 = text, 7 = 0"""
        mid = mido.MidiFile()
        l1l111ll111l_opy_ = list()
        l1l111lll1l1_opy_ = list()
        l1l111llll1l_opy_ = list()
        l1l111lll111_opy_ = {}
        l1l111l1lll1_opy_ = {}
        l11111ll_opy_ = 1
        tempo = int(480 / l11111ll_opy_)
        l1l111l1llll_opy_ = 115
        l1l111lllll1_opy_ = 0
        l1l111ll1ll1_opy_ = 0
        for element in self._1lll11lll_opy_.l1l11ll_opy_:
            if element.t == "part-list":
                for item in element.l1ll_opy_:
                    if item.l1ll1ll1l1_opy_ != "no":
                        l1ll1ll1l1_opy_ = item.l1ll1ll1l1_opy_
                    else:
                        l1ll1ll1l1_opy_ = "1"
                    if item.l11l1lll_opy_ != "no":
                        l11l1lll_opy_ = item.l11l1lll_opy_
                    else:
                        l11l1lll_opy_ = "1"
                    if item.l1l111ll_opy_ != "no":
                        l1l111ll_opy_ = item.l1l111ll_opy_
                    else:
                        l1l111ll_opy_ = "80"
                    l1l111lll1l1_opy_.append([int(l1ll1ll1l1_opy_) - 1, int(l11l1lll_opy_) - 1, int(l1l111ll_opy_.split(".")[0])])
            if element.t == "part":
                l1l111ll1ll1_opy_ = 0
                l1l111ll1l1l_opy_ = mido.MidiTrack()
                l1l111ll1l1l_opy_.name = str(l1l111lllll1_opy_)
                mid.tracks.append(l1l111ll1l1l_opy_)
                l1111lll_opy_ = 0
                l1l111ll111l_opy_.append([-1, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 0, 'program_change', l1l111lll1l1_opy_[l1l111lllll1_opy_][0]])
                l1l111ll111l_opy_.append([-1, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 0, 'control_change', l1l111lll1l1_opy_[l1l111lllll1_opy_][2], 7])
                for l1l11ll1l1_opy_ in element.l1lllll1_opy_:
                    l1l111ll1ll1_opy_ = 0
                    l1l111lll1ll_opy_ = 0
                    for event in l1l11ll1l1_opy_.l11l1l_opy_:
                        if event.t == "note":
                            if not event.rest:
                                midi_hight = 12 + event.l1l1ll1l1l_opy_ * 12 + l1l11l11ll1_opy_[event.step] + l1111lll_opy_
                                if event.l11lll11_opy_:
                                    midi_hight += l1l11l1l1l1_opy_[event.l11lll11_opy_]
                            if len(l1l111llll1l_opy_) > 0 and not event.l1lllll111_opy_:
                                l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 2, 'grace', midi_hight, event.text, l1l111l1llll_opy_])
                                l1l111llll1l_opy_ = list()
                            if not event.rest and event.l1lllll111_opy_:
                                l1l111llll1l_opy_.append(event)
                            elif not event.rest and not event.l1lll1ll11l_opy_ and event.l1l11111ll1_opy_ == 0:
                                l1l111lll1ll_opy_ += event.l1lll1l11l_opy_
                                l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 2, 'note_on', midi_hight, event.text, l1l111l1llll_opy_])
                                l1l111ll1ll1_opy_ += event.l1lll1l11l_opy_
                                l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 1, 'note_off', midi_hight, '', l1l111l1llll_opy_])
                            elif not event.rest and not event.l1lll1ll11l_opy_ and event.l1l11111ll1_opy_ in [1, 2]:
                                l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 2, 'chord1_on', midi_hight, '', l1l111l1llll_opy_])
                                l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_ + event.l1lll1l11l_opy_, 1, 'chord1_off', midi_hight, ''])
                            elif not event.rest and not event.l1lll1ll11l_opy_ and event.l1l11111ll1_opy_ == 3:
                                l1l111lll1ll_opy_ += event.l1lll1l11l_opy_
                                l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 2, 'chord3_on', midi_hight, event.text, l1l111l1llll_opy_])
                                l1l111ll1ll1_opy_ += event.l1lll1l11l_opy_
                                l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 1, 'chord3_off', midi_hight, ''])
                            elif event.rest:
                                l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 3, 'rest_on', 0, '', 0])
                                l1l111lll1ll_opy_ += event.l1lll1l11l_opy_
                                l1l111ll1ll1_opy_ += event.l1lll1l11l_opy_
                                l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 3, 'rest_off', 0, '', 0])
                            elif not event.rest and event.l1llll1llll_opy_ == "start" and event.l1l11111ll1_opy_ == 0:
                                l1l111lll1ll_opy_ += event.l1lll1l11l_opy_
                                l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 2, 'note_on', midi_hight, event.text, l1l111l1llll_opy_])
                                l1l111ll1ll1_opy_ += event.l1lll1l11l_opy_
                            elif not event.rest and event.l1llll1llll_opy_ == "stop-start" and event.l1l11111ll1_opy_ == 0:
                                l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 1, 'tie_on', midi_hight, event.text, 0])
                                l1l111lll1ll_opy_ += event.l1lll1l11l_opy_
                                l1l111ll1ll1_opy_ += event.l1lll1l11l_opy_
                                l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 2, 'tie_off', midi_hight, '', 0])
                            elif not event.rest and event.l1llll1llll_opy_ == "stop" and event.l1l11111ll1_opy_ == 0:
                                l1l111lll1ll_opy_ += event.l1lll1l11l_opy_
                                l1l111ll1ll1_opy_ += event.l1lll1l11l_opy_
                                l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 1, 'note_off', midi_hight, '', l1l111l1llll_opy_])
                            elif not event.rest and event.l1llll1llll_opy_ == "start" and event.l1l11111ll1_opy_ in [1, 2]:
                                l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 2, 'note_on', midi_hight, event.text, l1l111l1llll_opy_])
                            elif not event.rest and event.l1llll1llll_opy_ == "start" and event.l1l11111ll1_opy_ == 3:
                                l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 2, 'note_on', midi_hight, event.text, l1l111l1llll_opy_])
                                l1l111lll1ll_opy_ += event.l1lll1l11l_opy_
                                l1l111ll1ll1_opy_ += event.l1lll1l11l_opy_
                            elif not event.rest and event.l1llll1llll_opy_ == "stop-start" and event.l1l11111ll1_opy_ in [1, 2]:
                                l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 1, 'tie_on', midi_hight, event.text, 0])
                                l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 2, 'tie_off', midi_hight, '', 0])
                            elif not event.rest and event.l1llll1llll_opy_ == "stop-start" and event.l1l11111ll1_opy_ == 3:
                                l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 1, 'tie_on', midi_hight, event.text, 0])
                                l1l111lll1ll_opy_ += event.l1lll1l11l_opy_
                                l1l111ll1ll1_opy_ += event.l1lll1l11l_opy_
                                l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 2, 'tie_off', midi_hight, '', 0])
                            elif not event.rest and event.l1llll1llll_opy_ == "stop" and event.l1l11111ll1_opy_ in [1, 2]:
                                l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_ + event.l1lll1l11l_opy_, 1, 'note_off', midi_hight, event.text, l1l111l1llll_opy_])
                            elif not event.rest and event.l1llll1llll_opy_ == "stop" and event.l1l11111ll1_opy_ == 3:
                                l1l111ll1ll1_opy_ += event.l1lll1l11l_opy_
                                l1l111lll1ll_opy_ += event.l1lll1l11l_opy_
                                l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 1, 'note_off', midi_hight, event.text, l1l111l1llll_opy_])
                        elif event.t == "backup":
                            l1l111ll1ll1_opy_ -= event.l1lll1l11l_opy_
                            l1l111lll1ll_opy_ -= event.l1lll1l11l_opy_
                        elif event.t == "attributes":
                            for l1ll11llll1_opy_ in event.l1l1lllll11_opy_:
                                if l1ll11llll1_opy_.t == "divisions":
                                    l11111ll_opy_ = l1ll11llll1_opy_.l11111ll_opy_
                                    tempo = int(480 / l11111ll_opy_)
                        elif event.t == "sound":
                            if event.l1l1l111ll1_opy_ != "no":
                                l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 0, 'set_tempo', int(1000000 * 60 / int(event.l1l1l111ll1_opy_))])
                        elif event.t == "direction":
                            for l1ll11llll1_opy_ in event.l1ll1l1l111_opy_:
                                if l1ll11llll1_opy_.t == "sound":
                                    if l1ll11llll1_opy_.l1l1l111ll1_opy_ != "no":
                                        l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 0, 'set_tempo', int(1000000 * 60 / int(l1ll11llll1_opy_.l1l1l111ll1_opy_))])
                                elif l1ll11llll1_opy_.t == "dynamics":
                                    l1l111l1llll_opy_ = l1l11l1l1ll_opy_[l1ll11llll1_opy_.l1ll1l11l1_opy_]
                                elif l1ll11llll1_opy_.t == "metronome":
                                    l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 0, 'set_tempo', int(1000000 * 60 / int(l1ll11llll1_opy_.l1l1l11l1_opy_))])
                        elif event.t == "karaoke":
                            l1l111ll111l_opy_.append([l1l11ll1l1_opy_.l1llll1l1ll_opy_, l1l111lllll1_opy_, l1l111ll1ll1_opy_, 3, 'karaoke', 0, event.l1llll11l1_opy_, 0])
                    if l1l11ll1l1_opy_.l1llll1l1ll_opy_ not in l1l111lll111_opy_:
                        l1l111lll111_opy_[l1l11ll1l1_opy_.l1llll1l1ll_opy_] = {}
                    l1l111lll111_opy_[l1l11ll1l1_opy_.l1llll1l1ll_opy_][l1l111lllll1_opy_] = l1l111lll1ll_opy_
                l1l111lllll1_opy_ += 1
        for l1l11ll1l1_opy_, tracks in l1l111lll111_opy_.items():
            l1l111l1lll1_opy_[l1l11ll1l1_opy_] = max(tracks.values())
        l1l111l1ll1l_opy_ = sorted(l1l111ll111l_opy_)
        l1l111llllll_opy_ = 1
        l1l111ll11l1_opy_ = 0
        l1llll1l1ll_opy_ = - 1
        for l1l111ll1111_opy_, element in enumerate(l1l111l1ll1l_opy_):
            l1llll1l1ll_opy_ = element[0]
            l1l111lllll1_opy_ = element[1]
            if l1llll1l1ll_opy_ > 1 and l1llll1l1ll_opy_ > l1l111llllll_opy_:
                l1l111l1ll1l_opy_.insert(l1l111ll1111_opy_, [l1l111llllll_opy_, l1l111ll11l1_opy_, l1l111lll111_opy_[l1l111llllll_opy_][l1l111ll11l1_opy_], 3, 'measure_length'])
            if l1llll1l1ll_opy_ >= 0 and l1l111lllll1_opy_ > l1l111ll11l1_opy_:
                l1l111l1ll1l_opy_.insert(l1l111ll1111_opy_, [l1l111llllll_opy_, l1l111ll11l1_opy_, l1l111lll111_opy_[l1l111llllll_opy_][l1l111ll11l1_opy_], 3, 'measure_length'])
            l1l111llllll_opy_ = element[0]
            l1l111ll11l1_opy_ = element[1]
        #print(l1l111l1ll1l_opy_)
        l1l111ll1l11_opy_ = 0
        l1l111llllll_opy_ = 1
        l1l111ll11l1_opy_ = 0
        l1l111ll1lll_opy_ = 0
        try:
            l1lllll11ll1_opy_ = int(self.l1lllll11ll1_opy_)
        except:
            l1lllll11ll1_opy_ = 0
        try:
            l1llllll111l_opy_ = int(self.l1llllll111l_opy_)
        except:
            l1llllll111l_opy_ = len(l1l111lll111_opy_)
        l1l111llll11_opy_ = list(range(l1lllll11ll1_opy_, l1llllll111l_opy_ + 1))
        l1l111llll11_opy_.insert(0, -1)
        l1l111lll11l_opy_ = 0
        for event in l1l111l1ll1l_opy_:
            l1llll1l1ll_opy_ = event[0]
            l1l111lllll1_opy_ = event[1]
            if event[4] not in ['tie_on', 'tie_off']:
                l1l111lll11l_opy_ = 0
            if l1llll1l1ll_opy_ in l1l111llll11_opy_ or event[4] == 'set_tempo':
                if l1llll1l1ll_opy_ > l1l111llllll_opy_:
                    l1l111ll1l11_opy_ = 0
                    l1l111ll1lll_opy_ = 0
                if l1l111lllll1_opy_ > l1l111ll11l1_opy_:
                    l1l111ll1l11_opy_ = 0
                    l1l111ll1lll_opy_ = 0
                if event[4] in ['tie_on', 'tie_off']:
                    pass
                elif event[2] > l1l111ll1l11_opy_:
                    l1l111lll11l_opy_ = event[2] - l1l111ll1l11_opy_
                    l1l111ll1l11_opy_ = event[2]
                elif event[2] == l1l111ll1l11_opy_ and event[4] == 'note_off':
                    l1l111lll11l_opy_ = 0
                if event[4] not in ['measure_length', 'tie_on', 'tie_off']:
                    l1l111ll1lll_opy_ += l1l111lll11l_opy_
                l1l111llllll_opy_ = event[0]
                l1l111ll11l1_opy_ = event[1]
                if event[4] in ['note_on', 'chord1_on', 'chord3_on', 'tie_on_chord1_on', 'rest_on']:
                    mid.tracks[event[1]].append(mido.Message('note_on', note=event[5], velocity=event[7], time=l1l111lll11l_opy_ * tempo, channel=l1l111lll1l1_opy_[event[1]][1]))
                elif event[4] in ['note_off', 'chord1_off', 'chord3_off', 'tie_off_chord1_off', 'rest_off']:
                    mid.tracks[event[1]].append(mido.Message('note_off', note=event[5], time=l1l111lll11l_opy_ * tempo, channel=l1l111lll1l1_opy_[event[1]][1]))
                elif event[4] == 'program_change':
                    mid.tracks[event[1]].append(mido.Message('program_change', program=event[5], channel=l1l111lll1l1_opy_[event[1]][1]))
                elif event[4] == 'control_change':
                    mid.tracks[event[1]].append(mido.Message('control_change', control=7, value=event[5], channel=l1l111lll1l1_opy_[event[1]][1]))
                elif event[4] == 'set_tempo':
                    mid.tracks[event[1]].append(mido.MetaMessage('set_tempo', tempo=event[5], time=event[2]))
                elif event[4] == 'measure_length':
                    mid.tracks[event[1]].append(mido.Message('note_on', note=0, velocity=0, time=0, channel=l1l111lll1l1_opy_[event[1]][1]))
                    mid.tracks[event[1]].append(mido.Message('note_off', note=0, time=abs((l1l111l1lll1_opy_[event[0]] - l1l111ll1lll_opy_) * tempo), channel=l1l111lll1l1_opy_[event[1]][1]))
                elif event[4] == 'grace':
                    pass
        mid.save(l1l111ll11ll_opy_)