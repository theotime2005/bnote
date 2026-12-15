"""
Copyright (c)2021 eurobraille
This software is the proprietary of eurobraille and may not be copied,
distributed, published,or disclosed without express prior written permission.
"""
from .l11ll11l1l1_opy_ import *
class l11l1l1ll1l_opy_:
    def __init__(self, lou, l111111ll1_opy_, l1ll11l1ll_opy_, settings):
        self.lou = lou
        self._1llll1l111_opy_ = l111111ll1_opy_
        self._1lll11lll_opy_ = l1ll11l1ll_opy_
        (self._1ll11ll11_opy_, self._1l_opy_) = settings
        self._111ll1l1l1_opy_ = 1
        self.l11ll1ll11l_opy_ = True
        self.l11l11ll11l_opy_ = 0
        self.l111l1l111l_opy_ = True
        self.l11l1l1l11l_opy_ = 0
        self.l11l11ll1l1_opy_ = False
        self.l11l111l11l_opy_ = list()
        self.l11l1l1l111_opy_ = list()
    def l11l111ll_opy_(self, text):
        if self._1ll11ll11_opy_[self._1l_opy_]['braille_type'] == 'dot-8':
            return self.lou.to_dots_8(text).replace(b0, b7)
        else:
            return self.lou.l111l1ll1l1_opy_(self.lou.l11ll1l1lll_opy_(text)[0]).replace(b0, b7)
    def l1l1ll1lll_opy_(self, element):
        (l1l11lll1_opy_, braille) = l11lll11l1l_opy_.get((element.l1lll1l1l1_opy_, element.l1l11l1l11_opy_), (None, None))
        if l1l11lll1_opy_:
            return braille
        elif self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'name':
            return element.l1lll1l1l1_opy_
        elif self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'abbreviation':
            return element.l1l11l1l11_opy_
    def l111llll11l_opy_(self, element):
        (l1l11lll1_opy_, braille) = l11lll11l1l_opy_.get((element.l1lll1l1l1_opy_, element.l1l11l1l11_opy_), (None, None))
        if l1l11lll1_opy_:
            return braille
        elif self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'name' and element.l1lll1l1l1_opy_ != "no":
            return "".join([b56, b23, b23, b1234, self.l11l111ll_opy_(element.l1lll1l1l1_opy_)])
        elif self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'abbreviation':
            if element.l1l11l1l11_opy_ == "no":
                element.l1l11l1l11_opy_ = element.l1lll1l1l1_opy_
            return "".join([b56, b23, b23, b1234, self.l11l111ll_opy_(element.l1l11l1l11_opy_)])
    def l111l1l1lll_opy_(self, l11llllll11_opy_):
        _11l11l11l1_opy_ = ""
        _name = ""
        _111ll11ll1_opy_ = ""
        for i in self._1lll11lll_opy_.l1l11ll_opy_:
            if i.t == "part-list":
                _11l11l11l1_opy_ = i.l1ll_opy_[l11llllll11_opy_].l1lll111l11_opy_
                _name = i.l1ll_opy_[l11llllll11_opy_].l1lll1l1l1_opy_
                _111ll11ll1_opy_ = i.l1ll_opy_[l11llllll11_opy_].l1l11l1l11_opy_
        (l1l11lll1_opy_, braille) = l11lll11l1l_opy_.get((_name, _111ll11ll1_opy_), (None, None))
        if l1l11lll1_opy_:
            return braille
        elif self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'name':
            if _name != "":
                return "".join([b56, b23, b23, b1234, self.l11l111ll_opy_(_name)])
            else:
                return "".join([b56, b23, b23, b1234, self.l11l111ll_opy_(_11l11l11l1_opy_)])
        elif self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'abbreviation':
            if _111ll11ll1_opy_ != "":
                return "".join([b56, b23, b23, b1234, self.l11l111ll_opy_(_111ll11ll1_opy_)])
            else:
                return "".join([b56, b23, b23, b1234, self.l11l111ll_opy_(_11l11l11l1_opy_)])
    def l111lll11l1_opy_(self, l11lll11_opy_):
        return l11l111ll1l_opy_[l11lll11_opy_]
    def l111ll1llll_opy_(self, l1l1ll1l1l_opy_):
        return l1111lll1ll_opy_[l1l1ll1l1l_opy_]
    def l111l1l1ll1_opy_(self, step, type, l1l111l1111_opy_):
        if self._1ll11ll11_opy_[self._1l_opy_]['edit_mode'] in ['edit', 'listen']:
            return l11l1ll11l1_opy_[step, type][0]
        else:
            if self._1ll11ll11_opy_[self._1l_opy_]['notes_dots'] == '8_dots':
                return l11l1ll11l1_opy_[step, type][0]
            elif self._1ll11ll11_opy_[self._1l_opy_]['notes_dots'] == '6_dots':
                return l11l1ll11l1_opy_[step, type][1]
            elif self._1ll11ll11_opy_[self._1l_opy_]['notes_dots'] == '6_dots_with_group':
                if l1l111l1111_opy_ in [0, 1, 2, 3]:
                    return l11l1ll11l1_opy_[step, type][1]
                else:
                    return l11l1ll11l1_opy_[step, type][2]
    def l11l1llll11_opy_(self, dot):
        if dot:
            return b3
        else:
            return ""
    def l11ll11lll1_opy_(self, l11ll1ll1_opy_):
        if l11ll1ll1_opy_ not in l11l1lll1ll_opy_.keys():
            return ""
        if self._1ll11ll11_opy_[self._1l_opy_]['fingering']:
            return l11l1lll1ll_opy_[l11ll1ll1_opy_]
        else:
            return ""
    def l111l1ll11l_opy_(self, text):
        if self._1ll11ll11_opy_[self._1l_opy_]['lyrics'] == 'after_each_note' or self._1ll11ll11_opy_[self._1l_opy_]['edit_mode'] == 'edit':
            if text != "":
                return "".join([b0, b56, b23, self.l11l111ll_opy_(text), b0])
            else:
                return ""
        elif self._1ll11ll11_opy_[self._1l_opy_]['lyrics'] in ['before_each_section', 'after_each_section'] and self._1ll11ll11_opy_[self._1l_opy_]['edit_mode'] != 'edit':
            self.l11l1l1l111_opy_.append(self.l11l111ll_opy_(text))
            return ""
        else:
            return ""
    def l11lll111ll_opy_(self, l1llll1llll_opy_):
        if l1llll1llll_opy_ in ["start", "stop-start"]:
            return b4 + b14
        else:
            return ""
    def l111l1111l1_opy_(self):
        return b236
    def l11l111l1ll_opy_(self):
        return b6 + b236
    def l11lll11lll_opy_(self):
        return b46 + b236
    def l111l111lll_opy_(self):
        return b56 + b236
    def l11ll11llll_opy_(self):
        return b456 + b236
    def l111ll11lll_opy_(self):
        return b6 + b34
    def l111ll11111_opy_(self):
        return b126 + b123
    def l11l1111ll1_opy_(self):
        return b235
    def l11l1l1l1l1_opy_(self, l11ll1lll1l_opy_, l111l1111_opy_):
        if l11ll1lll1l_opy_ and l111l1111_opy_ == "no":
            return b5 + b235
        elif l11ll1lll1l_opy_ and l111l1111_opy_ == "yes":
            return b56 + b235
        if not l11ll1lll1l_opy_ and l111l1111_opy_ == "no":
            return "".join([b5, b235, b123])
        elif not l11ll1lll1l_opy_ and l111l1111_opy_ == "yes":
            return "".join([b56, b235, b123])
    def l11l1l111l1_opy_(self, l11l1ll111l_opy_, l1l11_opy_):
        l11l1l111l1_opy_ = ""
        if l11l1ll111l_opy_:
            l11l1l111l1_opy_ += b5
        l11l1l111l1_opy_ += b345 + b13
        if l1l11_opy_ == "down":
            l11l1l111l1_opy_ += b13
        return l11l1l111l1_opy_
    def l11ll11l111_opy_(self, l1ll1l11l1_opy_):
        return l11l111ll11_opy_[l1ll1l11l1_opy_]
    def l111l111ll1_opy_(self, l1ll1l11l11_opy_):
        if l1ll1l11l11_opy_ == "start":
            return b126 + b14
        elif l1ll1l11l11_opy_ == "stop":
            return b16 + b14
    def l1111lll1l1_opy_(self, l1l1llll1l1_opy_):
        if l1l1llll1l1_opy_ == "crescendo":
            return b345 + b14
        elif l1l1llll1l1_opy_ == "diminuendo":
            self.l11l11ll1l1_opy_ = False
            return b345 + b145
        elif l1l1llll1l1_opy_ == "stop":
            if self.l11l11ll1l1_opy_:
                return b345 + b25
            else:
                self.l11l11ll1l1_opy_ = True
                return b345 + b256
    def l11ll1l111l_opy_(self, l1ll111l_opy_):
        return "".join([b0, l111llllll1_opy_[l1ll111l_opy_], b0])
    def l11ll111ll1_opy_(self, l1ll1l111_opy_, l111l1ll1_opy_, symbol):
        l111l1l1l11_opy_ = ""
        for char in l1ll1l111_opy_:
            l111l1l1l11_opy_ += numeral_to_braille_high(char)
        l111ll1l1ll_opy_ = ""
        for char in l111l1ll1_opy_:
            l111ll1l1ll_opy_ += numeral_to_braille_low(char)
        braille = "".join([NumeralPrefix, l111l1l1l11_opy_, l111ll1l1ll_opy_, b0])
        if symbol == "common":
            braille = "".join([b46, b14, b0])
        if symbol == "cut":
            braille = "".join([b456, b14, b0])
        return braille
    def l11lll1l1l1_opy_(self, l1l1lll1ll_opy_, l1l11lll1ll_opy_, l1l1l11l1_opy_):
        if l1l1lll1ll_opy_ == "eighth":
            l11lll11l11_opy_ = b145
        elif l1l1lll1ll_opy_ == "quarter":
            l11lll11l11_opy_ = b1456
        elif l1l1lll1ll_opy_ == "half":
            l11lll11l11_opy_ = b1345
        elif l1l1lll1ll_opy_ == "whole":
            l11lll11l11_opy_ = b13456
        else:
            l11lll11l11_opy_ = b1345 + b135
        if l1l11lll1ll_opy_:
            l11ll111111_opy_ = b3
        else:
            l11ll111111_opy_ = ""
        l111ll1lll1_opy_ = ""
        for char in l1l1l11l1_opy_:
            l111ll1lll1_opy_ += numeral_to_braille_high(char)
        braille = "".join([b0, l11lll11l11_opy_, l11ll111111_opy_, b2356, NumeralPrefix, l111ll1lll1_opy_, b0])
        return braille
    def l11ll1l1l1l_opy_(self, l1l1l11l1_opy_):
        l11l11l111l_opy_ = round(float(l1l1l11l1_opy_))
        l11l1111l1l_opy_ = str(l11l11l111l_opy_)
        l111ll1lll1_opy_ = ""
        for char in l11l1111l1l_opy_:
            l111ll1lll1_opy_ += numeral_to_braille_high(char)
        braille = "".join([b0, b1456, b2356, b6, NumeralPrefix, l111ll1lll1_opy_, b0])
        return braille
    def l11l11lllll_opy_(self, l1l1ll11ll_opy_, l1111ll111l_opy_):
        l111ll1111l_opy_ = b0
        l11ll1l11ll_opy_ = b2356
        for char in str(l1l1ll11ll_opy_):
            l11ll1l11ll_opy_ += numeral_to_braille_high(char)
        l11ll1l11ll_opy_ += b2356 + b0
        if ((self._1ll11ll11_opy_[self._1l_opy_]['edit_mode'] in ['edit', 'listen'] and l1111ll111l_opy_) or (self._1ll11ll11_opy_[self._1l_opy_]['measure_b123'] and l1111ll111l_opy_)) and not self.l11ll1ll11l_opy_:
            l111ll1111l_opy_ += b123 + b0
        if self._1ll11ll11_opy_[self._1l_opy_]['measure_number'] and l1l1ll11ll_opy_ % int(self._1ll11ll11_opy_[self._1l_opy_]['measure_every']) == 0:
            l111ll1111l_opy_ += l11ll1l11ll_opy_
        if self.l11ll1ll11l_opy_:
            self.l11l11ll11l_opy_ += 1
            if self.l11l11ll11l_opy_ == self._111ll1l1l1_opy_:
                self.l11ll1ll11l_opy_ = False
        self.l111l1l111l_opy_ = True
        return l111ll1111l_opy_
    def l11l1111l11_opy_(self, interval):
        return l11l11l1111_opy_[interval]
    def l111l11llll_opy_(self, l11lll1l111_opy_):
        if l11lll1l111_opy_.location == "left" and l11lll1l111_opy_.l1l11l111l_opy_ == "1" and l11lll1l111_opy_.l1ll1l111ll_opy_ == "start":
            return b3456 + b2
        if l11lll1l111_opy_.location == "left" and l11lll1l111_opy_.l1l11l111l_opy_ == "2" and l11lll1l111_opy_.l1ll1l111ll_opy_ == "start":
            return b3456 + b23
        if l11lll1l111_opy_.location == "left" and l11lll1l111_opy_.l1l11l111l_opy_ == "3" and l11lll1l111_opy_.l1ll1l111ll_opy_ == "start":
            return b3456 + b25
        if l11lll1l111_opy_.location == "left" and l11lll1l111_opy_.l1l11l111l_opy_ == "4" and l11lll1l111_opy_.l1ll1l111ll_opy_ == "start":
            return b3456 + b256
        if l11lll1l111_opy_.location == "left" and l11lll1l111_opy_.l1lllll1l11_opy_ == "heavy-light" and l11lll1l111_opy_.repeat == "forward":
            return b126 + b2356
        if l11lll1l111_opy_.location == "right" and l11lll1l111_opy_.l1lllll1l11_opy_ == "light-heavy" and l11lll1l111_opy_.l1ll111ll11_opy_ and l11lll1l111_opy_.repeat == "backward":
            return b126 + b23
        if l11lll1l111_opy_.l1lllll1l11_opy_ == "light-light":
            return b126 + b13 + b3
        if l11lll1l111_opy_.l1lllll1l11_opy_ == "regular":
            return b0 + b123
        return b126 + b13
    def l1ll1llllll_opy_(self, sign, line, l11l1ll_opy_, l1llll1l11l_opy_, l11l111l111_opy_):
        l1111ll1l11_opy_ = l11ll111lll_opy_[sign]
        l111ll1l111_opy_ = l111llll1l1_opy_[line]
        if ((sign == "G" and line == "2") or (sign == "F" and line == "4") or (sign == "C" and line == "4")) and l11l111l111_opy_ not in ["double", "double-hand"]:
            l111ll1l111_opy_ = ""
        l11ll11111l_opy_ = l111l1ll111_opy_[l11l1ll_opy_]
        if l11l111l111_opy_ in ["no", "double"]:
            l111lll1111_opy_ = b123
        else:
            l111lll1111_opy_ = b13
        l111l11l1l1_opy_ = "".join([b345, l1111ll1l11_opy_, l111ll1l111_opy_, l111lll1111_opy_])
        l1ll1llllll_opy_ = "".join([b0, l111l11l1l1_opy_, l11ll11111l_opy_, b0])
        if self._1ll11ll11_opy_[self._1l_opy_]['clef']:
            return l1ll1llllll_opy_
        else:
            return ""
    def l11l11llll1_opy_(self, words):
        if self._1ll11ll11_opy_[self._1l_opy_]['words']:
            l11l1l1111l_opy_ = words.strip()
            return "".join([b0, b345, b345, self.l11l111ll_opy_(l11l1l1111l_opy_), b3, b0])
        else:
            return ""
    def l1111llll1l_opy_(self, l1ll1ll1ll1_opy_, l1ll1111ll1_opy_):
        if l1ll1111ll1_opy_ in ['page number', 'part name']:
            return ""
        l11ll1ll111_opy_ = {
            "title": "".join([b56, b23, b23, b14, b2345]),
            "subtitle": "".join([b56, b23, b23, b14, b234]),
            "composer": "".join([b56, b23, b23, b14, b14]),
            "lyricist": "".join([b56, b23, b23, b14, b123]),
            "arranger": "".join([b56, b23, b23, b14, b1]),
            "rights": "".join([b56, b23, b23, b14, b1235]),
            "no": "".join([b56, b23, b23, b14, b2456])
        }
        l11l1l1lll1_opy_ = l11ll1ll111_opy_.get(l1ll1111ll1_opy_, "")
        if self._1ll11ll11_opy_[self._1l_opy_]['credit_words']:
            l11l1111111_opy_ = l1ll1ll1ll1_opy_.strip()
            return l11l1l1lll1_opy_ + b25 + self.l11l111ll_opy_(l11l1111111_opy_)
        else:
            return ""
    def l11l1lll1l1_opy_(self, title):
        if self._1ll11ll11_opy_[self._1l_opy_]['credit_words']:
            l11ll1lllll_opy_ = title.strip()
            return "".join([b56, b23, b23, b2456, b2345, b25, self.l11l111ll_opy_(l11ll1lllll_opy_)])
        else:
            return ""
    def l11ll1llll1_opy_(self, l1l1ll11ll_opy_):
        if self._1ll11ll11_opy_[self._1l_opy_]['credit_words']:
            l111ll1ll1l_opy_ = l1l1ll11ll_opy_.strip()
            return "".join([b56, b23, b23, b2456, b1345, b25, self.l11l111ll_opy_(l111ll1ll1l_opy_)])
        else:
            return ""
    def l11l1ll1lll_opy_(self, l1llll11l1_opy_):
        if self._1ll11ll11_opy_[self._1l_opy_]['karaoke'] and l1llll11l1_opy_ != "":
            return "".join([b0, b56, b23, b23, b13, self.l11l111ll_opy_(l1llll11l1_opy_), b0])
        else:
            return ""
    def l111lllll11_opy_(self, l11l111llll_opy_, l1ll1ll1l1_opy_):
        return "".join([b56, b23, b3, b134, b1234, b36, self.l11l111ll_opy_(l11l111llll_opy_), b25, self.l11l111ll_opy_(l1ll1ll1l1_opy_)])
    def l11ll111l1l_opy_(self, l11l111llll_opy_, l11l1lll_opy_):
        return "".join([b56, b23, b3, b134, b14, b36, self.l11l111ll_opy_(l11l111llll_opy_), b25, self.l11l111ll_opy_(l11l1lll_opy_)])
    def l11l11ll111_opy_(self, l11l111llll_opy_, l1l111ll_opy_):
        return "".join([b56, b23, b3, b134, b1236, b36, self.l11l111ll_opy_(l11l111llll_opy_), b25, self.l11l111ll_opy_(l1l111ll_opy_)])
    def l11l1l11lll_opy_(self, element, l1ll111l111_opy_):
        l1ll1lll11_opy_ = ""
        if l1ll111l111_opy_ != 0:
            if self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'name':
                l1ll1lll11_opy_ = "".join([b56, b23, b3, b2345, b1235, b145, b24, b36, self.l11l111ll_opy_(element.l1lll1l1l1_opy_), b25, self.l11l111ll_opy_(l1ll111l111_opy_)])
            elif self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'abbreviation':
                l1ll1lll11_opy_ = "".join([b56, b23, b3, b2345, b1235, b145, b24, b36, self.l11l111ll_opy_(element.l1l11l1l11_opy_), b25, self.l11l111ll_opy_(l1ll111l111_opy_)])
            return l1ll1lll11_opy_
        else:
            return ""
    def l11l1ll1111_opy_(self, element, l1l1l111111_opy_):
        l1ll1lll11_opy_ = ""
        if l1l1l111111_opy_ !=0:
            if self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'name':
                l1ll1lll11_opy_ = "".join([b56, b23, b3, b2345, b1235, b14, b125, b36, self.l11l111ll_opy_(element.l1lll1l1l1_opy_), b25, self.l11l111ll_opy_(l1l1l111111_opy_)])
            elif self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'abbreviation':
                l1ll1lll11_opy_ = "".join([b56, b23, b3, b2345, b1235, b14, b125, b36, self.l11l111ll_opy_(element.l1l11l1l11_opy_), b25, self.l11l111ll_opy_(l1l1l111111_opy_)])
            return l1ll1lll11_opy_
        else:
            return ""
    def l111ll11l11_opy_(self, element, l1ll11ll111_opy_):
        l1ll1lll11_opy_ = ""
        if l1ll11ll111_opy_ !=0:
            if self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'name':
                l1ll1lll11_opy_ = "".join([b56, b23, b3, b2345, b1235, b135, b14, b36, self.l11l111ll_opy_(element.l1lll1l1l1_opy_), b25, self.l11l111ll_opy_(l1ll11ll111_opy_)])
            elif self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'abbreviation':
                l1ll1lll11_opy_ = "".join([b56, b23, b3, b2345, b1235, b135, b14, b36, self.l11l111ll_opy_(element.l1l11l1l11_opy_), b25, self.l11l111ll_opy_(l1ll11ll111_opy_)])
            return l1ll1lll11_opy_
        else:
            return ""
    def l111l1lllll_opy_(self, element, l1ll1lll11l_opy_, l1l1l1l1lll_opy_):
        l1ll1lll11_opy_ = ""
        if l1ll1lll11l_opy_:
            if self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'name':
                l1ll1lll11_opy_ = "".join([b56, b23, b3, b2345, b1235, b145, b135, b36, self.l11l111ll_opy_(element.l1lll1l1l1_opy_), b25])
            elif self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'abbreviation':
                l1ll1lll11_opy_ = "".join([b56, b23, b3, b2345, b1235, b145, b135, b36, self.l11l111ll_opy_(element.l1l11l1l11_opy_), b25])
            if l1l1l1l1lll_opy_ != "":
                l1ll1lll11_opy_ += self.l11l111ll_opy_(l1l1l1l1lll_opy_)
            return l1ll1lll11_opy_
        else:
            return ""
    def l111ll111ll_opy_(self, l1l1ll11ll_opy_):
        l111l1l1l1l_opy_ = ""
        for char in l1l1ll11ll_opy_:
            braille_char = numeral_to_braille_high((char))
            l111l1l1l1l_opy_ += braille_char
        return "".join([b3456, l111l1l1l1l_opy_])
    def l11l11111ll_opy_(self, l1l1ll11ll_opy_):
        if l1l1ll11ll_opy_ == "1":
            return b2356
        else:
            l111l1l1l1l_opy_ = ""
            for char in l1l1ll11ll_opy_:
                braille_char = numeral_to_braille_high((char))
                l111l1l1l1l_opy_ += braille_char
            return "".join([b3456, l111l1l1l1l_opy_])
    def section(self, list, l11l1111lll_opy_):
        l = len(list)
        r = int(l / l11l1111lll_opy_) + (l % l11l1111lll_opy_ > 0)
        return [list[k * l11l1111lll_opy_: (k + 1) * l11l1111lll_opy_] for k in range(r)]
    def l11l111111l_opy_(self, l11ll_opy_, values):
        l11l11ll1ll_opy_ = list()
        first = 0
        values.append(len(l11ll_opy_) + 1)
        for k in values:
            l11l11ll1ll_opy_.append(l11ll_opy_[first:k - 1])
            first = k - 1
        return l11l11ll1ll_opy_
    def l11l1ll1l11_opy_(self, sec):
        empty = True
        l111ll1l111_opy_ = "".join([b56, b23, b23, b13456])
        for l1l11ll1l1_opy_ in sec:
            index = 0
            empty = True
            for item in l1l11ll1l1_opy_[3]:
                if l1l11ll1l1_opy_[3][index] != "":
                    if empty:
                        l111ll1l111_opy_ += l1l11ll1l1_opy_[3][index]
                    else:
                        l111ll1l111_opy_ += b36 + l1l11ll1l1_opy_[3][index]
                    empty = False
                index += 1
            l111ll1l111_opy_ += b0
        if not empty:
            self._1llll1l111_opy_(l111ll1l111_opy_)
    def l111ll1l11l_opy_(self, element, l11lll11111_opy_):
        for sec in l11lll11111_opy_:
            if self._1ll11ll11_opy_[self._1l_opy_]['lyrics'] == 'before_each_section':
                self.l11l1ll1l11_opy_(sec)
            if self._111ll1l1l1_opy_ == 1:
                l111ll1l111_opy_ = self.l111llll11l_opy_(element)
            else:
                l111ll1l111_opy_ = "".join([self.l111llll11l_opy_(element), b36, b12, b1235, b16])
            for l1l11ll1l1_opy_ in sec:
                index = 0
                for item in l1l11ll1l1_opy_[0]:
                    l111ll1l111_opy_ += l1l11ll1l1_opy_[0][index]
                    index += 1
            if self._1llll1l111_opy_:
                self._1llll1l111_opy_(l111ll1l111_opy_)
            if self._111ll1l1l1_opy_ >= 2:
                l111ll1l111_opy_ = "".join([self.l111llll11l_opy_(element), b36, b12, b1235, b126])
                for l1l11ll1l1_opy_ in sec:
                    index = 0
                    for item in l1l11ll1l1_opy_[1]:
                        l111ll1l111_opy_ += l1l11ll1l1_opy_[1][index]
                        index += 1
                if self._1llll1l111_opy_:
                    self._1llll1l111_opy_(l111ll1l111_opy_)
            if self._111ll1l1l1_opy_ >= 3:
                l111ll1l111_opy_ = "".join([self.l111llll11l_opy_(element), b36, b12, b1235, b146])
                for l1l11ll1l1_opy_ in sec:
                    index = 0
                    for item in l1l11ll1l1_opy_[2]:
                        l111ll1l111_opy_ += l1l11ll1l1_opy_[1][index]
                        index += 1
                if self._1llll1l111_opy_:
                    self._1llll1l111_opy_(l111ll1l111_opy_)
            if self._1ll11ll11_opy_[self._1l_opy_]['lyrics'] == 'after_each_section':
                self.l11l1ll1l11_opy_(sec)
    def l11l1lll111_opy_(self):
        def l111l1lll1l_opy_(braille="", l1llll1l11l_opy_=1):
            if self.l11lll1ll1l_opy_:
                if l1llll1l11l_opy_ == 1:
                    l11l11lll11_opy_.append(braille)
                elif l1llll1l11l_opy_ == 2:
                    l1111ll1lll_opy_.append(braille)
                elif l1llll1l11l_opy_ == 3:
                    l11lll111l1_opy_.append(braille)
                elif l1llll1l11l_opy_ == 0:
                    self.l11l111l11l_opy_.append(braille)
        def l111llll1ll_opy_(l1111ll11l1_opy_):
            if self._111ll1l1l1_opy_ == 1:
                l111l1llll1_opy_ = self.l111llll11l_opy_(element)
            else:
                l111l1llll1_opy_ = "".join([self.l111llll11l_opy_(element), b36, b12, b1235, b16])
            for l1l11ll1l1_opy_ in l1111ll11l1_opy_:
                index = 0
                for item in l1l11ll1l1_opy_[0]:
                    if l1l11ll1l1_opy_[0][index] is not None:
                        l111l1llll1_opy_ += l1l11ll1l1_opy_[0][index]
                    index +=1
            if self._1llll1l111_opy_:
                self._1llll1l111_opy_(l111l1llll1_opy_)
            l11ll1ll1ll_opy_ = ""
            if self._111ll1l1l1_opy_ >= 2:
                l11ll1ll1ll_opy_ = "".join([self.l111llll11l_opy_(element), b36, b12, b1235, b126])
            for l1l11ll1l1_opy_ in l1111ll11l1_opy_:
                index = 0
                for item in l1l11ll1l1_opy_[1]:
                    if l1l11ll1l1_opy_[1][index] is not None:
                        l11ll1ll1ll_opy_ += l1l11ll1l1_opy_[1][index]
                    index +=1
            if self._1llll1l111_opy_:
                self._1llll1l111_opy_(l11ll1ll1ll_opy_)
            l11ll11l11l_opy_ = ""
            if self._111ll1l1l1_opy_ >= 3:
                l11ll11l11l_opy_ = "".join([self.l111llll11l_opy_(element), b36, b12, b1235, b146])
            for l1l11ll1l1_opy_ in l1111ll11l1_opy_:
                index = 0
                for item in l1l11ll1l1_opy_[2]:
                    if l1l11ll1l1_opy_[2][index] is not None:
                        l11ll11l11l_opy_ += l1l11ll1l1_opy_[2][index]
                    index +=1
            if self._1llll1l111_opy_:
                self._1llll1l111_opy_(l11ll11l11l_opy_)
        def l111l11lll1_opy_(l1111ll11l1_opy_, l11llllll11_opy_):
            if self._111ll1l1l1_opy_ == 1:
                l111l1llll1_opy_ = self.l111l1l1lll_opy_(l11llllll11_opy_)
            else:
                l111l1llll1_opy_ = "".join([self.l111l1l1lll_opy_(l11llllll11_opy_), b36, b12, b1235, b16])
            for l1l11ll1l1_opy_ in l1111ll11l1_opy_:
                index = 0
                for item in l1l11ll1l1_opy_[0]:
                    if l1l11ll1l1_opy_[0][index] is not None:
                        l111l1llll1_opy_ += l1l11ll1l1_opy_[0][index]
                    index +=1
            if self._1llll1l111_opy_:
                self._1llll1l111_opy_(l111l1llll1_opy_)
            l11ll1ll1ll_opy_ = ""
            if self._111ll1l1l1_opy_ >= 2:
                l11ll1ll1ll_opy_ = "".join([self.l111l1l1lll_opy_(l11llllll11_opy_), b36, b12, b1235, b126])
            for l1l11ll1l1_opy_ in l1111ll11l1_opy_:
                index = 0
                for item in l1l11ll1l1_opy_[1]:
                    if l1l11ll1l1_opy_[1][index] is not None:
                        l11ll1ll1ll_opy_ += l1l11ll1l1_opy_[1][index]
                    index +=1
            if self._1llll1l111_opy_:
                self._1llll1l111_opy_(l11ll1ll1ll_opy_)
            l11ll11l11l_opy_ = ""
            if self._111ll1l1l1_opy_ >= 3:
                l11ll11l11l_opy_ = "".join([self.l111l1l1lll_opy_(l11llllll11_opy_), b36, b12, b1235, b146])
            for l1l11ll1l1_opy_ in l1111ll11l1_opy_:
                index = 0
                for item in l1l11ll1l1_opy_[2]:
                    if l1l11ll1l1_opy_[2][index] is not None:
                        l11ll11l11l_opy_ += l1l11ll1l1_opy_[2][index]
                    index +=1
            if self._1llll1l111_opy_:
                self._1llll1l111_opy_(l11ll11l11l_opy_)
        def l111l1l11ll_opy_():
            index = 0
            for item in self.l11l111l11l_opy_:
                if self._1llll1l111_opy_:
                    self._1llll1l111_opy_(item)
                index +=1
            self.l11l111l11l_opy_.clear()
            if self._1ll11ll11_opy_[self._1l_opy_]['edit_mode'] in ['edit', 'listen']:
                l111llll1ll_opy_(l1111ll11l1_opy_)
            else:
                if self._1ll11ll11_opy_[self._1l_opy_]['section'] == 'system':
                    l111l11l111_opy_ = self.l11l111111l_opy_(l1111ll11l1_opy_, l1l1l11llll_opy_)
                    self.l111ll1l11l_opy_(element, l111l11l111_opy_)
                elif self._1ll11ll11_opy_[self._1l_opy_]['section'] == 'total_part':
                    l111llll1ll_opy_(l1111ll11l1_opy_)
                else:
                    l11lll11111_opy_ = self.section(l1111ll11l1_opy_, int(self._1ll11ll11_opy_[self._1l_opy_]['measures_per_section']))
                    self.l111ll1l11l_opy_(element, l11lll11111_opy_)
        def l11l11l11ll_opy_():
            index = 0
            for item in self.l11l111l11l_opy_:
                if self._1llll1l111_opy_:
                    self._1llll1l111_opy_(item)
                index +=1
            self.l11l111l11l_opy_.clear()
            try:
                l11lll1ll11_opy_ = len(self.l11l1lllll1_opy_[0][0])
            except:
                l11lll1ll11_opy_ = -1
            if self._1ll11ll11_opy_[self._1l_opy_]['section'] == 'number':
                l1llll_opy_ = 0
                l111l11ll1l_opy_ = list()
                while l1llll_opy_ < l11lll1ll11_opy_:
                    l11llllll11_opy_ = 0
                    for part in self.l11l1lllll1_opy_:
                        self._111ll1l1l1_opy_ = part[2]
                        for l1l11ll1l1_opy_ in part[0][l1llll_opy_: min(l1llll_opy_ + int(self._1ll11ll11_opy_[self._1l_opy_]['measures_per_section']), len(part[0]))]:
                            l111l11ll1l_opy_.append(l1l11ll1l1_opy_)
                        l111l11lll1_opy_(l111l11ll1l_opy_, l11llllll11_opy_)
                        l111l11ll1l_opy_.clear()
                        l11llllll11_opy_ += 1
                    l1llll_opy_ += int(self._1ll11ll11_opy_[self._1l_opy_]['measures_per_section'])
            elif self._1ll11ll11_opy_[self._1l_opy_]['section'] == 'system':
                l111l111111_opy_ = list()
                for part in self.l11l1lllll1_opy_:
                    for system in part[1]:
                        l111l111111_opy_.append(system - 1)
                l11ll1l1ll1_opy_ = sorted(l111l111111_opy_)
                l11l11l1l1l_opy_ = list()
                for i in l11ll1l1ll1_opy_:
                    if i not in l11l11l1l1l_opy_:
                        l11l11l1l1l_opy_.append(i)
                l11l11l1l1l_opy_.append(l11lll1ll11_opy_)
                l1llll_opy_ = 0
                l111l11ll1l_opy_ = list()
                l11l11111l1_opy_ = 0
                for system in l11l11l1l1l_opy_:
                    l11llllll11_opy_ = 0
                    for part in self.l11l1lllll1_opy_:
                        self._111ll1l1l1_opy_ = part[2]
                        for l1l11ll1l1_opy_ in part[0][l1llll_opy_:min(l1llll_opy_+system - l11l11111l1_opy_, len(part[0]))]:
                            l111l11ll1l_opy_.append(l1l11ll1l1_opy_)
                        l111l11lll1_opy_(l111l11ll1l_opy_, l11llllll11_opy_)
                        l111l11ll1l_opy_.clear()
                        l11llllll11_opy_ += 1
                    l1llll_opy_ += system - l11l11111l1_opy_
                    l11l11111l1_opy_ = system
        def l11l1l1llll_opy_(l1lll1l11l_opy_, l11111ll_opy_, l1llll1l11l_opy_):
            l111l111l11_opy_ = (l1lll1l11l_opy_ / l11111ll_opy_) // 1
            while l111l111l11_opy_ > 0:
                if l111l111l11_opy_ >= 4:
                    l111l1lll1l_opy_(self.l111l1l1ll1_opy_("no", l111ll1l1_opy_.l11lllllll1_opy_.l11llll11ll_opy_, 0), l1llll1l11l_opy_)
                    l111l111l11_opy_ -= 4
                if l111l111l11_opy_ >= 2:
                    l111l1lll1l_opy_(self.l111l1l1ll1_opy_("no", l111ll1l1_opy_.l11lllllll1_opy_.l11lll1lll1_opy_, 0), l1llll1l11l_opy_)
                    l111l111l11_opy_ -= 2
                if l111l111l11_opy_ >= 1:
                    l111l1lll1l_opy_(self.l111l1l1ll1_opy_("no", l111ll1l1_opy_.l11lllllll1_opy_.l11llll1ll1_opy_, 0), l1llll1l11l_opy_)
                    l111l111l11_opy_ -= 1
            l11ll1l1111_opy_ = (l1lll1l11l_opy_ / l11111ll_opy_) % 1
            if l11ll1l1111_opy_ >= 1 / 2:
                l111l1lll1l_opy_(self.l111l1l1ll1_opy_("no", l111ll1l1_opy_.l11lllllll1_opy_.l1l1111l1ll_opy_, 0), l1llll1l11l_opy_)
                l11ll1l1111_opy_ -= 1 / 2
            if l11ll1l1111_opy_ >= 1 / 4:
                l111l1lll1l_opy_(self.l111l1l1ll1_opy_("no", l111ll1l1_opy_.l11lllllll1_opy_.l1l111l11ll_opy_, 0), l1llll1l11l_opy_)
                l11ll1l1111_opy_ -= 1 / 4
            if l11ll1l1111_opy_ >= 1 / 8:
                l111l1lll1l_opy_(self.l111l1l1ll1_opy_("no", l111ll1l1_opy_.l11lllllll1_opy_.l1l111l1ll1_opy_, 0), l1llll1l11l_opy_)
                l11ll1l1111_opy_ -= 1 / 8
            if l11ll1l1111_opy_ >= 1 / 16:
                l111l1lll1l_opy_(self.l111l1l1ll1_opy_("no", l111ll1l1_opy_.l11lllllll1_opy_.l1l111ll1ll_opy_, 0), l1llll1l11l_opy_)
                l11ll1l1111_opy_ -= 1 / 16
            if l11ll1l1111_opy_ >= 1 / 32:
                l111l1lll1l_opy_(self.l111l1l1ll1_opy_("no", l111ll1l1_opy_.l11lllllll1_opy_.l11llll1l1l_opy_, 0), l1llll1l11l_opy_)
                l11ll1l1111_opy_ -= 1 / 32
            if l11ll1l1111_opy_ >= 1 / 64:
                l111l1lll1l_opy_(self.l111l1l1ll1_opy_("no", l111ll1l1_opy_.l11lllllll1_opy_.l11llll1lll_opy_, 0), l1llll1l11l_opy_)
                l11ll1l1111_opy_ -= 1 / 64
            if l11ll1l1111_opy_ >= 1 / 128:
                l111l1lll1l_opy_(self.l111l1l1ll1_opy_("no", l111ll1l1_opy_.l11lllllll1_opy_.l11llll11l1_opy_, 0), l1llll1l11l_opy_)
                l11ll1l1111_opy_ -= 1 / 128
            if l11ll1l1111_opy_ >= 1 / 256:
                l111l1lll1l_opy_(self.l111l1l1ll1_opy_("no", l111ll1l1_opy_.l11lllllll1_opy_.l11llll111l_opy_, 0), l1llll1l11l_opy_)
                l11ll1l1111_opy_ -= 1 / 256
        l111l1l11l1_opy_ = True
        l1111lllll1_opy_ = 0 # for groups of l1l1l111ll_opy_
        self.l111ll11l1l_opy_ = False # l1ll1l_opy_ for l1l1l1l1_opy_-l1ll11l1_opy_ in a part, insert a sign for l1111llllll_opy_ l11l1l1l1ll_opy_
        self._111ll1l1l1_opy_ = 1
        l1ll111l_opy_ = 0
        l111lll1l11_opy_ = 0
        l11l1l111ll_opy_ = ""
        l11l1llllll_opy_ = ""
        l111l11l1ll_opy_ = ""
        l1l11ll1l_opy_ = False
        l111l1111ll_opy_ = False # l1ll1l_opy_ for braille l1l1ll1l1l_opy_ which l11l111lll1_opy_ on the first note of the l1l11ll11_opy_ for l111l1l1111_opy_
        l111lllllll_opy_ = False # l1ll1l_opy_ for braille l1l1ll1l1l_opy_ which l11l111lll1_opy_ of the first note of the l1l11ll11_opy_ for l11l111l1l1_opy_
        l11l1l1ll11_opy_ = False # l1ll1l_opy_ for braille l1l1ll1l1l_opy_ which l11l111lll1_opy_ of the first note of the l1l11ll11_opy_ for l1111ll1ll1_opy_
        self.l11l11ll1l1_opy_ = True # l1ll1l_opy_ to l111l11ll11_opy_ the l1111lll11l_opy_ end of l1l1l1ll1_opy_ b345 + b25 for end l1111llll11_opy_, b345 + b256 for end l11l1ll1ll1_opy_
        l11l1ll11ll_opy_ = True
        self.l11ll1ll11l_opy_ = True
        self.l11l111l11l_opy_ = list()
        self.l11ll11ll1l_opy_ = list()
        self.l11l1llll1l_opy_ = list()
        self.l11l1lllll1_opy_ = list()
        self._1lll1lll_opy_ = self._1ll11ll11_opy_[self._1l_opy_]['ascending_chords']
        self._11ll111l11_opy_ = list()
        self.l11lll1ll1l_opy_ = True
        l111l1ll1ll_opy_ = False
        l111lll1ll1_opy_ = list()
        for element in self._1lll11lll_opy_.l1l11ll_opy_:
            if element.t == "part":
                self._111ll1l1l1_opy_ = 1
                for l1l11ll1l1_opy_ in element.l1lllll1_opy_:
                    for event in l1l11ll1l1_opy_.l11l1l_opy_:
                        if event.t == "attributes":
                            for l1ll11llll1_opy_ in event.l1l1lllll11_opy_:
                                if l1ll11llll1_opy_.t == "staves":
                                    self._111ll1l1l1_opy_ = int(l1ll11llll1_opy_.l1ll11l1_opy_)
                        if event.t == "note":
                            if event.l1llll1l11l_opy_ > self._111ll1l1l1_opy_:
                                self._111ll1l1l1_opy_ = event.l1llll1l11l_opy_
                l111lll1ll1_opy_.append([element.l1lll111l11_opy_, element.l1lll1l1l1_opy_, element.l1l11l1l11_opy_, self._111ll1l1l1_opy_])
        l111ll1ll11_opy_ = list()
        for part in l111lll1ll1_opy_:
            if part[3] == 1:
                l111ll1ll11_opy_.append([part[0], part[0], part[1], part[1], part[2], part[2], 1, "no", "no", "no", "no"])
            else:
                l111ll1ll11_opy_.append([part[0], part[0] + "-br1", part[1], part[1] + "-br1", part[2], part[2] + "-br1", part[3], "no", "no", "no", "no"])
            if part[3] >= 2:
                l111ll1ll11_opy_.append([part[0], part[0] + "-br2", part[1], part[1] + "-br2", part[2], part[2] + "-br2", 2, "no", "no", "no", "no"])
            if part[3] >= 3:
                l111ll1ll11_opy_.append([part[0], part[0] + "-br3", part[1], part[1] + "-br3", part[2], part[2] + "-br3", 3, "no", "no", "no", "no"])
        l11ll1l11l1_opy_ = 0
        l11l11l1ll1_opy_ = 1 # l1ll1l_opy_ for l111l11111l_opy_ l1l1l1lll1_opy_ or for forward
        l1l11l1ll1_opy_ = 0
        l11111ll_opy_ = 1
        for element in self._1lll11lll_opy_.l1l11ll_opy_:
            if element.t == "braille-global":
                l11l1ll1l_opy_ = ""
                for event in element.l1ll11ll1l1_opy_:
                    if event.t == "global-key":
                        l1ll111l_opy_ = event.l1ll111l_opy_
                        l111lll1l11_opy_ = event.l1ll111l_opy_
                        l11l1ll1l_opy_ += self.l11ll1l111l_opy_(event.l1ll111l_opy_)
                    elif event.t == "global-time":
                        l1ll1l111_opy_ = event.l1ll1l111_opy_
                        l11l1l111ll_opy_ = event.l1ll1l111_opy_
                        l111l1ll1_opy_ = event.l111l1ll1_opy_
                        l11l1llllll_opy_ = event.l111l1ll1_opy_
                        l111l11l1ll_opy_ =event.symbol
                        l11l1ll1l_opy_ += self.l11ll111ll1_opy_(event.l1ll1l111_opy_, event.l111l1ll1_opy_, event.symbol)
                if l11l1ll1l_opy_ != "":
                    l111l1lll1l_opy_(l11l1ll1l_opy_, 0)
            if element.t == "credit":
                l111l1lll1l_opy_(self.l1111llll1l_opy_(element.l1ll1ll1ll1_opy_, element.l1ll1111ll1_opy_), 0)
            if element.t == "work":
                if element.l1l11ll1111_opy_ != "no":
                    l111l1lll1l_opy_(self.l11ll1llll1_opy_(element.l1l11ll1111_opy_), 0)
                if element.l1lll1l1l11_opy_ != "no":
                    l111l1lll1l_opy_(self.l11l1lll1l1_opy_(element.l1lll1l1l11_opy_), 0)
            if element.t == "part-list":
                l1111ll1l1l_opy_ = 0
                for item in element.l1ll_opy_:
                    l1111ll1l1l_opy_ += 1
                    self._11ll111l11_opy_.append(item.l1ll1lll1l1_opy_)
                    for info in l111ll1ll11_opy_:
                        if info[0] == item.l1lll111l11_opy_:
                            info[7] = item.l1ll1lll1l1_opy_
                    if item.l1ll1ll1l1_opy_ != "no":
                        for info in l111ll1ll11_opy_:
                            if info[0] == item.l1lll111l11_opy_:
                                info[8] = item.l1ll1ll1l1_opy_
                        for part in l111lll1ll1_opy_:
                            if part[0] == item.l1lll111l11_opy_ and part[3] == 1:
                                self.l11ll11ll1l_opy_.append([l1111ll1l1l_opy_, self.l111lllll11_opy_(self.l1l1ll1lll_opy_(item), item.l1ll1ll1l1_opy_)])
                            elif part[0] == item.l1lll111l11_opy_ and part[3] >= 2:
                                self.l11ll11ll1l_opy_.append([l1111ll1l1l_opy_, self.l111lllll11_opy_(self.l1l1ll1lll_opy_(item) + "-br1", item.l1ll1ll1l1_opy_)])
                                self.l11ll11ll1l_opy_.append([l1111ll1l1l_opy_, self.l111lllll11_opy_(self.l1l1ll1lll_opy_(item) + "-br2", item.l1ll1ll1l1_opy_)])
                            if part[0] == item.l1lll111l11_opy_ and part[3] == 3:
                                self.l11ll11ll1l_opy_.append([l1111ll1l1l_opy_, self.l111lllll11_opy_(self.l1l1ll1lll_opy_(item) + "-br3", item.l1ll1ll1l1_opy_)])
                    if item.l11l1lll_opy_ != "no":
                        for info in l111ll1ll11_opy_:
                            if info[0] == item.l1lll111l11_opy_:
                                info[9] = item.l11l1lll_opy_
                        for part in l111lll1ll1_opy_:
                            if part[0] == item.l1lll111l11_opy_ and part[3] == 1:
                                self.l11ll11ll1l_opy_.append([l1111ll1l1l_opy_, self.l11ll111l1l_opy_(self.l1l1ll1lll_opy_(item), item.l11l1lll_opy_)])
                            elif part[0] == item.l1lll111l11_opy_ and part[3] >= 2:
                                self.l11ll11ll1l_opy_.append([l1111ll1l1l_opy_, self.l11ll111l1l_opy_(self.l1l1ll1lll_opy_(item) + "-br1", item.l11l1lll_opy_)])
                                self.l11ll11ll1l_opy_.append([l1111ll1l1l_opy_, self.l11ll111l1l_opy_(self.l1l1ll1lll_opy_(item) + "-br2", item.l11l1lll_opy_)])
                            if part[0] == item.l1lll111l11_opy_ and part[3] == 3:
                                self.l11ll11ll1l_opy_.append([l1111ll1l1l_opy_, self.l11ll111l1l_opy_(self.l1l1ll1lll_opy_(item) + "-br3", item.l11l1lll_opy_)])
                    if item.l1l111ll_opy_ != "no":
                        for info in l111ll1ll11_opy_:
                            if info[0] == item.l1lll111l11_opy_:
                                info[10] = item.l1l111ll_opy_
                        for part in l111lll1ll1_opy_:
                            if part[0] == item.l1lll111l11_opy_ and part[3] == 1:
                                self.l11ll11ll1l_opy_.append([l1111ll1l1l_opy_, self.l11l11ll111_opy_(self.l1l1ll1lll_opy_(item), item.l1l111ll_opy_)])
                            elif part[0] == item.l1lll111l11_opy_ and part[3] >= 2:
                                self.l11ll11ll1l_opy_.append([l1111ll1l1l_opy_, self.l11l11ll111_opy_(self.l1l1ll1lll_opy_(item) + "-br1", item.l1l111ll_opy_)])
                                self.l11ll11ll1l_opy_.append([l1111ll1l1l_opy_, self.l11l11ll111_opy_(self.l1l1ll1lll_opy_(item) + "-br2", item.l1l111ll_opy_)])
                            if part[0] == item.l1lll111l11_opy_ and part[3] == 3:
                                self.l11ll11ll1l_opy_.append([l1111ll1l1l_opy_, self.l11l11ll111_opy_(self.l1l1ll1lll_opy_(item) + "-br3", item.l1l111ll_opy_)])
                self.l11ll1111l1_opy_ = False
                for part in self._11ll111l11_opy_:
                    if part != self._1ll11ll11_opy_[self._1l_opy_]['ascending_chords']:
                        self.l11ll1111l1_opy_ = True
            if element.t == "part":
                l1l11l1ll1_opy_ += 1
                self._111ll1l1l1_opy_ = l111lll1ll1_opy_ [l11ll1l11l1_opy_][3]
                if self._111ll1l1l1_opy_ >= 2:
                    self.l111ll11l1l_opy_ = True
                l111l111l1l_opy_ = - 1
                l11ll1lll11_opy_ = - 7
                l11l1l11l11_opy_ = - 1
                l11l1ll1l1l_opy_ = - 7
                l111lll11ll_opy_ = - 1
                l11l1l11ll1_opy_ = - 7
                l11l1ll11ll_opy_ = True
                self.l11ll1ll11l_opy_ = True
                self.l11l11ll11l_opy_ = 0
                l111l11l11l_opy_ = False
                l1111ll11l1_opy_ = list()
                l1l1l11llll_opy_ = list()
                if self._11ll111l11_opy_[l11ll1l11l1_opy_] == "1" or element.l1lll1l1l1_opy_ in [l11ll1lll1_opy_, l111lll1l1_opy_, l11lll1lll_opy_]:
                    self._1lll1lll_opy_ = True
                elif self._11ll111l11_opy_[l11ll1l11l1_opy_] == "-1" or element.l1lll1l1l1_opy_ in [l11lll1l11_opy_, l11llllll1_opy_, l1111l1lll_opy_]:
                    self._1lll1lll_opy_ = False
                for l1l11ll1l1_opy_ in element.l1lllll1_opy_:
                    if self.l11l1l1l11l_opy_ > 0:
                        self.l11l1l1l11l_opy_ -= 1
                        l1111ll11l1_opy_.append([[], [], [], []])
                        continue
                    l11l11lll11_opy_ = list()
                    l1111ll1lll_opy_ = list()
                    l11lll111l1_opy_ = list()
                    self.l11l1l1l111_opy_ = list()
                    l11l11l_opy_ = list()
                    if self.l111ll11l1l_opy_ and self.l11ll1ll11l_opy_:
                        l111l1lll1l_opy_("".join([b0, b46, b46, b345, b0]), 1)
                        l111l1lll1l_opy_("".join([b0, b456, b456, b345, b0]), 2)
                        if self._111ll1l1l1_opy_ >= 3:
                            l111l1lll1l_opy_("".join([b0, b456, b456, b345, b0]), 3)
                    if self.l11ll1111l1_opy_ and self.l11ll1ll11l_opy_ and element.l1lll1l1l1_opy_ not in [l11lll1l11_opy_, l11ll1lll1_opy_, l11llllll1_opy_, l111lll1l1_opy_, l1111l1lll_opy_, l11lll1lll_opy_]:
                        if self._11ll111l11_opy_[l11ll1l11l1_opy_] == "1":
                            l111l1lll1l_opy_("".join([b0, b456, b456, b345, b0]), 1)
                        elif self._11ll111l11_opy_[l11ll1l11l1_opy_] == "-1":
                            l111l1lll1l_opy_("".join([b0, b46, b46, b345, b0]), 1)
                    l111l1lll1l_opy_(self.l11l11lllll_opy_(l1l11ll1l1_opy_.l1llll1l1ll_opy_, l11l1ll11ll_opy_), 1)
                    if self._111ll1l1l1_opy_ >= 2:
                        l111l1lll1l_opy_(self.l11l11lllll_opy_(l1l11ll1l1_opy_.l1llll1l1ll_opy_, l11l1ll11ll_opy_), 2)
                    if self._111ll1l1l1_opy_ >= 3:
                        l111l1lll1l_opy_(self.l11l11lllll_opy_(l1l11ll1l1_opy_.l1llll1l1ll_opy_, l11l1ll11ll_opy_), 3)
                    l11l1ll11ll_opy_ = True
                    if l111l11l11l_opy_:
                        try:
                            l111l111l1l_opy_ = - 1
                            l11ll1lll11_opy_ = - 7
                            l11l1l11l11_opy_ = - 1
                            l11l1ll1l1l_opy_ = - 7
                            l111lll11ll_opy_ = - 1
                            l11l1l11ll1_opy_ = - 7
                            l111l11l11l_opy_ = False
                        except:
                            pass
                    for event in l1l11ll1l1_opy_.l11l1l_opy_:
                        if event.t == "direction":
                            for l1ll11llll1_opy_ in event.l1ll1l1l111_opy_:
                                if l1ll11llll1_opy_.t == "words":
                                    l111l1lll1l_opy_(self.l11l11llll1_opy_(l1ll11llll1_opy_.words), l1ll11llll1_opy_.l1llll1l11l_opy_)
                                elif l1ll11llll1_opy_.t == "dynamics":
                                    l111l1lll1l_opy_(self.l11ll11l111_opy_(l1ll11llll1_opy_.l1ll1l11l1_opy_), event.l1llll1l11l_opy_)
                                    if event.l1llll1l11l_opy_ == 1:
                                        l111l111l1l_opy_ = - 1
                                        l11ll1lll11_opy_ = - 7
                                    elif event.l1llll1l11l_opy_ == 2:
                                        l11l1l11l11_opy_ = - 1
                                        l11l1ll1l1l_opy_ = - 7
                                    elif event.l1llll1l11l_opy_ == 3:
                                        l111lll11ll_opy_ = - 1
                                        l11l1l11ll1_opy_ = - 7
                                elif l1ll11llll1_opy_.t == "pedal":
                                    l111l1lll1l_opy_(self.l111l111ll1_opy_(l1ll11llll1_opy_.l1ll1l11l11_opy_), event.l1llll1l11l_opy_)
                                elif l1ll11llll1_opy_.t == "wedge":
                                    l111l1lll1l_opy_(self.l1111lll1l1_opy_(l1ll11llll1_opy_.l1l1llll1l1_opy_), event.l1llll1l11l_opy_)
                                    if event.l1llll1l11l_opy_ == 1:
                                        l111l111l1l_opy_ = - 1
                                        l11ll1lll11_opy_ = - 7
                                    elif event.l1llll1l11l_opy_ == 2:
                                        l11l1l11l11_opy_ = - 1
                                        l11l1ll1l1l_opy_ = - 7
                                    elif event.l1llll1l11l_opy_ == 3:
                                        l111lll11ll_opy_ = - 1
                                        l11l1l11ll1_opy_ = - 7
                                elif l1ll11llll1_opy_.t == "metronome":
                                    l111l1lll1l_opy_(self.l11lll1l1l1_opy_(l1ll11llll1_opy_.l1l1lll1ll_opy_, l1ll11llll1_opy_.l1l11lll1ll_opy_, l1ll11llll1_opy_.l1l1l11l1_opy_), event.l1llll1l11l_opy_)
                                elif l1ll11llll1_opy_.t == "sound":
                                    if l1ll11llll1_opy_.l1l1l111ll1_opy_ != "no":
                                        l111l1lll1l_opy_(self.l11ll1l1l1l_opy_(l1ll11llll1_opy_.l1l1l111ll1_opy_), event.l1llll1l11l_opy_)
                        if event.t == "backup" and event.l111llll111_opy_:
                            l111l1lll1l_opy_(b126 + b345, event.l1llll1l11l_opy_)
                            if event.l1llll1l11l_opy_ == 1:
                                l111l111l1l_opy_ = - 1
                                l11ll1lll11_opy_ = - 7
                            elif event.l1llll1l11l_opy_ == 2:
                                l11l1l11l11_opy_ = - 1
                                l11l1ll1l1l_opy_ = - 7
                            elif event.l1llll1l11l_opy_ == 3:
                                l111lll11ll_opy_ = - 1
                                l11l1l11ll1_opy_ = - 7
                            l111l11l11l_opy_ = True
                        if event.t == "backup" and not event.l111llll111_opy_:
                            l11l11l_opy_ = list()
                        if event.t == "backup" and event.l1lll1l11l_opy_ < l111lll111l_opy_:
                            l11l1l1llll_opy_(l111lll111l_opy_ - event.l1lll1l11l_opy_, l11111ll_opy_, l11l11l1ll1_opy_)
                        if event.t == "forward":
                            if event.l1lll1l11l_opy_ == l111lll111l_opy_:
                                l111l1lll1l_opy_(self.l111l1l1ll1_opy_("no", l111ll1l1_opy_.l11lllllll1_opy_.l11llll11ll_opy_, 0), 1)
                                if self._111ll1l1l1_opy_ >=2:
                                    l111l1lll1l_opy_(self.l111l1l1ll1_opy_("no", l111ll1l1_opy_.l11lllllll1_opy_.l11llll11ll_opy_, 0), 2)
                                if self._111ll1l1l1_opy_ >= 3:
                                    l111l1lll1l_opy_(self.l111l1l1ll1_opy_("no", l111ll1l1_opy_.l11lllllll1_opy_.l11llll11ll_opy_, 0), 3)
                            else:
                                l11l1l1llll_opy_(event.l1lll1l11l_opy_, l11111ll_opy_, l11l11l1ll1_opy_)
                        if event.t == "attributes":
                            for l1ll11llll1_opy_ in event.l1l1lllll11_opy_:
                                if l1ll11llll1_opy_.t == "key":
                                    l1ll111l_opy_ = l1ll11llll1_opy_.l1ll111l_opy_
                                    if l1ll111l_opy_ != l111lll1l11_opy_:
                                        l111l1lll1l_opy_(self.l11ll1l111l_opy_(l1ll111l_opy_), 1)
                                        if self._111ll1l1l1_opy_ >=2:
                                            l111l1lll1l_opy_(self.l11ll1l111l_opy_(l1ll111l_opy_), 2)
                                        if self._111ll1l1l1_opy_ >=3:
                                            l111l1lll1l_opy_(self.l11ll1l111l_opy_(l1ll111l_opy_), 3)
                                elif l1ll11llll1_opy_.t == "time" and (l1ll11llll1_opy_.l1ll1l111_opy_ != l11l1l111ll_opy_ or l1ll11llll1_opy_.l111l1ll1_opy_ != l11l1llllll_opy_ or l1ll11llll1_opy_.symbol != l111l11l1ll_opy_):
                                    l1ll1l111_opy_ = l1ll11llll1_opy_.l1ll1l111_opy_
                                    l111l1ll1_opy_ = l1ll11llll1_opy_.l111l1ll1_opy_
                                    l111lll111l_opy_ = int(int(l1ll1l111_opy_) * 4 / int(l111l1ll1_opy_) * l11111ll_opy_)
                                    l111l1lll1l_opy_(self.l11ll111ll1_opy_(l1ll11llll1_opy_.l1ll1l111_opy_, l1ll11llll1_opy_.l111l1ll1_opy_, l1ll11llll1_opy_.symbol), 1)
                                    if self._111ll1l1l1_opy_ >=2:
                                        l111l1lll1l_opy_(self.l11ll111ll1_opy_(l1ll11llll1_opy_.l1ll1l111_opy_, l1ll11llll1_opy_.l111l1ll1_opy_, l1ll11llll1_opy_.symbol), 2)
                                    if self._111ll1l1l1_opy_ >=3:
                                        l111l1lll1l_opy_(self.l11ll111ll1_opy_(l1ll11llll1_opy_.l1ll1l111_opy_, l1ll11llll1_opy_.l111l1ll1_opy_, l1ll11llll1_opy_.symbol), 3)
                                elif l1ll11llll1_opy_.t == "clef":
                                    l111l1lll1l_opy_(self.l1ll1llllll_opy_(l1ll11llll1_opy_.sign, l1ll11llll1_opy_.line, l1ll11llll1_opy_.l11l1ll_opy_, l1ll11llll1_opy_.l11ll1l1l11_opy_, l1ll11llll1_opy_.l1ll1llllll_opy_), l1ll11llll1_opy_.l11ll1l1l11_opy_)
                                elif l1ll11llll1_opy_.t == "transpose":
                                    self.l11ll11ll1l_opy_.append([l1l11l1ll1_opy_, self.l11l1l11lll_opy_(element, l1ll11llll1_opy_.l1ll111l111_opy_)])
                                    self.l11ll11ll1l_opy_.append([l1l11l1ll1_opy_, self.l11l1ll1111_opy_(element, l1ll11llll1_opy_.l1l1l111111_opy_)])
                                    self.l11ll11ll1l_opy_.append([l1l11l1ll1_opy_, self.l111ll11l11_opy_(element, l1ll11llll1_opy_.l1ll11ll111_opy_)])
                                    self.l11ll11ll1l_opy_.append([l1l11l1ll1_opy_, self.l111l1lllll_opy_(element, l1ll11llll1_opy_.l1ll1lll11l_opy_, l1ll11llll1_opy_.l1l1l1l1lll_opy_)])
                                elif l1ll11llll1_opy_.t == "measure-style":
                                    if l1ll11llll1_opy_.l11llllll_opy_ != "no":
                                        self.l11l1l1l11l_opy_ = int(l1ll11llll1_opy_.l11llllll_opy_) - 1
                                        l111l1lll1l_opy_(self.l111ll111ll_opy_(l1ll11llll1_opy_.l11llllll_opy_), 1)
                                        if self._111ll1l1l1_opy_ >= 2:
                                            l111l1lll1l_opy_(self.l111ll111ll_opy_(l1ll11llll1_opy_.l11llllll_opy_), 2)
                                        if self._111ll1l1l1_opy_ >= 3:
                                            l111l1lll1l_opy_(self.l111ll111ll_opy_(l1ll11llll1_opy_.l11llllll_opy_), 3)
                                    if l1ll11llll1_opy_.l11lll1111l_opy_ != "no" and l1ll11llll1_opy_.l11l11lll1l_opy_ != "stop":
                                        l111l1lll1l_opy_(self.l11l11111ll_opy_(l1ll11llll1_opy_.l11lll1111l_opy_), 1)
                                        if self._111ll1l1l1_opy_ >= 2:
                                            l111l1lll1l_opy_(self.l11l11111ll_opy_(l1ll11llll1_opy_.l11lll1111l_opy_), 2)
                                        if self._111ll1l1l1_opy_ >= 3:
                                            l111l1lll1l_opy_(self.l11l11111ll_opy_(l1ll11llll1_opy_.l11lll1111l_opy_), 3)
                                        self.l11lll1ll1l_opy_ = False
                                    if l1ll11llll1_opy_.l11lll1111l_opy_ != "no" and l1ll11llll1_opy_.l11l11lll1l_opy_ == "stop":
                                        self.l11lll1ll1l_opy_ = True
                                        l111l1lll1l_opy_(self.l11l11lllll_opy_(l1l11ll1l1_opy_.l1llll1l1ll_opy_, l11l1ll11ll_opy_), 1)
                                elif l1ll11llll1_opy_.t == "divisions":
                                    l11111ll_opy_ = l1ll11llll1_opy_.l11111ll_opy_
                                    if l11l1l111ll_opy_ != "" and l11l1llllll_opy_ != "":
                                        l111lll111l_opy_ = int(int(l11l1l111ll_opy_) * 4 / int(l11l1llllll_opy_) * l11111ll_opy_)
                        if event.t == "barline":
                            l111l1lll1l_opy_(self.l111l11llll_opy_(event), 1)
                            if self._111ll1l1l1_opy_ >=2:
                                l111l1lll1l_opy_(self.l111l11llll_opy_(event), 2)
                            if self._111ll1l1l1_opy_ >=3:
                                l111l1lll1l_opy_(self.l111l11llll_opy_(event), 3)
                            if event.l1lllll1l11_opy_ == "light-light":
                                l11l1ll11ll_opy_ = False
                            l111l111l1l_opy_ = - 1
                            l11ll1lll11_opy_ = - 7
                            l11l1l11l11_opy_ = - 1
                            l11l1ll1l1l_opy_ = - 7
                            l111lll11ll_opy_ = - 1
                            l11l1l11ll1_opy_ = - 7
                        if event.t == "note" and event.l1l1l111l1l_opy_ == 3 and event.l1l1l111l11_opy_ == 2 and not event.l1l11ll11_opy_:
                            if not event.l1lllll111_opy_:
                                l1111lllll1_opy_ +=1
                            if l1111lllll1_opy_ == 1 and not event.l1lllll111_opy_:
                                l111l1lll1l_opy_(b23, event.l1llll1l11l_opy_)
                            if l1111lllll1_opy_ ==3:
                                l1111lllll1_opy_ -=3
                        if event.t == "note" and event.l1lllll111_opy_:
                            if event.l1111l11l_opy_ == "yes" or event.l1111l11l_opy_ == "missing":
                                l111l1lll1l_opy_(b26, event.l1llll1l11l_opy_)
                            if event.l1111l11l_opy_ == "no":
                                l111l1lll1l_opy_(b5 + b26, event.l1llll1l11l_opy_)
                        if event.t == "note" and event.l1ll111l1_opy_:
                            l111l1lll1l_opy_(self.l111l1111l1_opy_(), event.l1llll1l11l_opy_)
                        if event.t == "note" and event.l1l111ll1l_opy_:
                            l111l1lll1l_opy_(self.l11l111l1ll_opy_(), event.l1llll1l11l_opy_)
                        if event.t == "note" and event.l1llll1111_opy_:
                            l111l1lll1l_opy_(self.l11lll11lll_opy_(), event.l1llll1l11l_opy_)
                        if event.t == "note" and event.l1ll1ll_opy_:
                            l111l1lll1l_opy_(self.l111l111lll_opy_(), event.l1llll1l11l_opy_)
                        if event.t == "note" and event.l111111_opy_:
                            l111l1lll1l_opy_(self.l11ll11llll_opy_(), event.l1llll1l11l_opy_)
                        if event.t == "note" and event.l1111ll1_opy_:
                            l111l1lll1l_opy_(self.l11l1111ll1_opy_(), event.l1llll1l11l_opy_)
                        if event.t == "note" and event.l1111111l_opy_:
                            l111l1lll1l_opy_(self.l11l1l1l1l1_opy_(True, event.l1l11lll1l_opy_), event.l1llll1l11l_opy_)
                        if event.t == "note" and event.l1l1l11lll_opy_:
                            l111l1lll1l_opy_(self.l11l1l1l1l1_opy_(False, event.l111l1111_opy_), event.l1llll1l11l_opy_)
                        if event.t == "note" and event.l1l1l111l_opy_ and event.l1l11111ll1_opy_ == 1:
                            l111l1lll1l_opy_(self.l11l1l111l1_opy_(False, event.l1lll11l11l_opy_), event.l1llll1l11l_opy_)
                        if event.t == "note" and event.l11ll1_opy_ and event.l1l11111ll1_opy_ == 1:
                            l111l1lll1l_opy_(self.l11l1l111l1_opy_(True, event.l1l11ll1l11_opy_), event.l1llll1l11l_opy_)
                        if event.t == "note" and event.l1l11111ll1_opy_ == 0:
                            l11l11l1ll1_opy_ = event.l1llll1l11l_opy_
                            if event.l1l1lll1l_opy_ == "natural":
                                l111l1lll1l_opy_(self.l111lll11l1_opy_(l111ll1l1_opy_.l1l11l11lll_opy_.l1l11l1ll11_opy_), event.l1llll1l11l_opy_)
                            if (event.step, event.l11lll11_opy_) not in l111lll1lll_opy_[l1ll111l_opy_] and (event.step, event.l11lll11_opy_) not in l11l11l_opy_:
                                l111l1lll1l_opy_(self.l111lll11l1_opy_(event.l11lll11_opy_), event.l1llll1l11l_opy_)
                            for l11lll11_opy_ in l111lll1lll_opy_[l1ll111l_opy_]:
                                if l11lll11_opy_[0] == event.step and l11lll11_opy_[1] != event.l11lll11_opy_:
                                    l11l11l_opy_.append((event.step, event.l11lll11_opy_))
                            if event.l11lll11_opy_ != "no" and (event.step, event.l11lll11_opy_) not in l111lll1lll_opy_[l1ll111l_opy_] and (event.step, event.l11lll11_opy_) not in l11l11l_opy_:
                                l11l11l_opy_.append((event.step, event.l11lll11_opy_))
                            i = 0
                            for l111lllll1l_opy_ in l11l11l_opy_:
                                if l111lllll1l_opy_[0] == event.step and l111lllll1l_opy_[1] != event.l11lll11_opy_:
                                    del l11l11l_opy_[i]
                                    l11l11l_opy_.append((event.step, event.l11lll11_opy_))
                                i += 1
                            if self._1ll11ll11_opy_[self._1l_opy_]['section'] == 'system' and self.l111l1l111l_opy_ and l1l11ll1l1_opy_.l1llll1l1ll_opy_ in l1l1l11llll_opy_ and self._1ll11ll11_opy_[self._1l_opy_]['edit_mode'] in ['read', 'expert']:
                                l111l1lll1l_opy_(self.l111ll1llll_opy_(event.l1l1ll1l1l_opy_), event.l1llll1l11l_opy_)
                            elif self._1ll11ll11_opy_[self._1l_opy_]['section'] == 'number' and self.l111l1l111l_opy_ and (l1l11ll1l1_opy_.l1llll1l1ll_opy_ - 1) % int(self._1ll11ll11_opy_[self._1l_opy_]['measures_per_section']) == 0 and self._1ll11ll11_opy_[self._1l_opy_]['edit_mode'] in ['read', 'expert']:
                                l111l1lll1l_opy_(self.l111ll1llll_opy_(event.l1l1ll1l1l_opy_), event.l1llll1l11l_opy_)
                            elif event.l1llll1l11l_opy_ == 1:
                                if l111l1111ll_opy_ == False and (abs(event.l11lll11ll1_opy_ - l11ll1lll11_opy_) > 4 or (abs(event.l11lll11ll1_opy_ - l11ll1lll11_opy_) > 2 and event.l1l1ll1l1l_opy_ != l111l111l1l_opy_)):
                                    l111l1lll1l_opy_(self.l111ll1llll_opy_(event.l1l1ll1l1l_opy_), event.l1llll1l11l_opy_)
                                if l111l1111ll_opy_ and (abs(event.l11lll11ll1_opy_ - l11ll11l1ll_opy_) > 4 or (abs(event.l11lll11ll1_opy_ - l11ll11l1ll_opy_) > 2 and event.l1l1ll1l1l_opy_ != l11l1lll11l_opy_)):
                                    l111l1lll1l_opy_(self.l111ll1llll_opy_(event.l1l1ll1l1l_opy_), event.l1llll1l11l_opy_)
                            elif event.l1llll1l11l_opy_ == 2:
                                if l111lllllll_opy_ == False and (abs(event.l11lll11ll1_opy_ - l11l1ll1l1l_opy_) > 4 or (abs(event.l11lll11ll1_opy_ - l11l1ll1l1l_opy_) > 2 and event.l1l1ll1l1l_opy_ != l11l1l11l11_opy_)):
                                    l111l1lll1l_opy_(self.l111ll1llll_opy_(event.l1l1ll1l1l_opy_), event.l1llll1l11l_opy_)
                                if l111lllllll_opy_ and (abs(event.l11lll11ll1_opy_ - l111lll1l1l_opy_) > 4 or (abs(event.l11lll11ll1_opy_ - l111lll1l1l_opy_) > 2 and event.l1l1ll1l1l_opy_ != l11l11l1lll_opy_)):
                                    l111l1lll1l_opy_(self.l111ll1llll_opy_(event.l1l1ll1l1l_opy_), event.l1llll1l11l_opy_)
                            elif event.l1llll1l11l_opy_ == 3:
                                if l11l1l1ll11_opy_ == False and (abs(event.l11lll11ll1_opy_ - l11l1l11ll1_opy_) > 4 or (abs(event.l11lll11ll1_opy_ - l11l1l11ll1_opy_) > 2 and event.l1l1ll1l1l_opy_ != l111lll11ll_opy_)):
                                    l111l1lll1l_opy_(self.l111ll1llll_opy_(event.l1l1ll1l1l_opy_), event.l1llll1l11l_opy_)
                                if l11l1l1ll11_opy_ and (abs(event.l11lll11ll1_opy_ - l111l1lll11_opy_) > 4 or (abs(event.l11lll11ll1_opy_ - l111l1lll11_opy_) > 2 and event.l1l1ll1l1l_opy_ != l11l1l11l1l_opy_)):
                                    l111l1lll1l_opy_(self.l111ll1llll_opy_(event.l1l1ll1l1l_opy_), event.l1llll1l11l_opy_)
                            l111l1lll1l_opy_(self.l111l1l1ll1_opy_(event.step, event.type, event.l1l111l1111_opy_) + self.l11l1llll11_opy_(event.dot) + self.l11ll11lll1_opy_(event.l11ll1ll1_opy_) + self.l11lll111ll_opy_(event.l1llll1llll_opy_) + self.l111l1ll11l_opy_(event.text), event.l1llll1l11l_opy_)
                            if event.l1l1ll1l1l_opy_ !=100:
                                if event.l1llll1l11l_opy_ == 1:
                                    l111l111l1l_opy_ = event.l1l1ll1l1l_opy_
                                    l11ll1lll11_opy_ = event.l11lll11ll1_opy_
                                elif event.l1llll1l11l_opy_ == 2:
                                    l11l1l11l11_opy_ = event.l1l1ll1l1l_opy_
                                    l11l1ll1l1l_opy_ = event.l11lll11ll1_opy_
                                elif event.l1llll1l11l_opy_ == 3:
                                    l111lll11ll_opy_ = event.l1l1ll1l1l_opy_
                                    l11l1l11ll1_opy_ = event.l11lll11ll1_opy_
                            if event.l1l1111l_opy_ == "stop":
                                l1l11ll1l_opy_ = False
                            if event.l1l1111l_opy_ in ["start", "continue"] or l1l11ll1l_opy_ == True:
                                l111l1lll1l_opy_(b14, event.l1llll1l11l_opy_)
                                l1l11ll1l_opy_ = True
                            if event.l1llll1l11l_opy_ == 1:
                                l111l1111ll_opy_ = False
                            elif event.l1llll1l11l_opy_ == 2:
                                l111lllllll_opy_ = False
                            elif event.l1llll1l11l_opy_ == 3:
                                l11l1l1ll11_opy_ = False
                            self.l111l1l111l_opy_ = False
                        if event.t == "note" and event.l1l11111ll1_opy_ in [1, 2, 3]:
                            self.l11l1llll1l_opy_.append(event)
                        if event.t == "note" and event.l1l11111ll1_opy_ == 3:
                            if event.l1llll1l11l_opy_ == 1:
                                l111l1111ll_opy_ = True
                            elif event.l1llll1l11l_opy_ == 2:
                                l111lllllll_opy_ = True
                            elif event.l1llll1l11l_opy_ == 3:
                                l11l1l1ll11_opy_ = True
                            if self.l111ll11l1l_opy_:
                                if event.l1llll1l11l_opy_ ==1:
                                    self.l11ll11ll11_opy_ = sorted(self.l11l1llll1l_opy_, key=lambda note: note.l11lll11ll1_opy_, reverse=True)
                                else:
                                    self.l11ll11ll11_opy_ = sorted(self.l11l1llll1l_opy_, key=lambda note: note.l11lll11ll1_opy_)
                            else:
                                if self._1lll1lll_opy_:
                                    self.l11ll11ll11_opy_ = sorted(self.l11l1llll1l_opy_, key = lambda note: note.l11lll11ll1_opy_)
                                else:
                                    self.l11ll11ll11_opy_ = sorted(self.l11l1llll1l_opy_, key = lambda note: note.l11lll11ll1_opy_, reverse = True)
                            l11lll1l1ll_opy_ = self.l11ll11ll11_opy_[0].l11lll11ll1_opy_
                            l1111lll111_opy_ = self.l11ll11ll11_opy_[0].l1l1ll1l1l_opy_
                            if event.l1llll1l11l_opy_ == 1:
                                l11ll11l1ll_opy_ = self.l11ll11ll11_opy_[0].l11lll11ll1_opy_
                                l11l1lll11l_opy_ = self.l11ll11ll11_opy_[0].l1l1ll1l1l_opy_
                            elif event.l1llll1l11l_opy_ == 2:
                                l111lll1l1l_opy_ = self.l11ll11ll11_opy_[0].l11lll11ll1_opy_
                                l11l11l1lll_opy_ = self.l11ll11ll11_opy_[0].l1l1ll1l1l_opy_
                            elif event.l1llll1l11l_opy_ == 3:
                                l111l1lll11_opy_ = self.l11ll11ll11_opy_[0].l11lll11ll1_opy_
                                l11l1l11l1l_opy_ = self.l11ll11ll11_opy_[0].l1l1ll1l1l_opy_
                            for l11lll1l11l_opy_, l11l11l1l11_opy_ in enumerate(self.l11ll11ll11_opy_):
                                if l11lll1l11l_opy_ == 0:
                                    if l11l11l1l11_opy_.l1l1lll1l_opy_ == "natural":
                                        l111l1lll1l_opy_(self.l111lll11l1_opy_(l111ll1l1_opy_.l1l11l11lll_opy_.l1l11l1ll11_opy_), l11l11l1l11_opy_.l1llll1l11l_opy_)
                                    if (l11l11l1l11_opy_.step, l11l11l1l11_opy_.l11lll11_opy_) not in l111lll1lll_opy_[l1ll111l_opy_] and (l11l11l1l11_opy_.step, l11l11l1l11_opy_.l11lll11_opy_) not in l11l11l_opy_:
                                        l111l1lll1l_opy_(self.l111lll11l1_opy_(l11l11l1l11_opy_.l11lll11_opy_), l11l11l1l11_opy_.l1llll1l11l_opy_)
                                    for l11lll11_opy_ in l111lll1lll_opy_[l1ll111l_opy_]:
                                        if l11lll11_opy_[0] == l11l11l1l11_opy_.step and l11lll11_opy_[1] != l11l11l1l11_opy_.l11lll11_opy_:
                                            l11l11l_opy_.append((l11l11l1l11_opy_.step, l11l11l1l11_opy_.l11lll11_opy_))
                                    if l11l11l1l11_opy_.l11lll11_opy_ != "no" and (l11l11l1l11_opy_.step, l11l11l1l11_opy_.l11lll11_opy_) not in l111lll1lll_opy_[l1ll111l_opy_] and (l11l11l1l11_opy_.step, l11l11l1l11_opy_.l11lll11_opy_) not in l11l11l_opy_:
                                        l11l11l_opy_.append((l11l11l1l11_opy_.step, l11l11l1l11_opy_.l11lll11_opy_))
                                    i = 0
                                    for l111lllll1l_opy_ in l11l11l_opy_:
                                        if l111lllll1l_opy_[0] == l11l11l1l11_opy_.step and l111lllll1l_opy_[1] != l11l11l1l11_opy_.l11lll11_opy_:
                                            del l11l11l_opy_[i]
                                            l11l11l_opy_.append((l11l11l1l11_opy_.step, l11l11l1l11_opy_.l11lll11_opy_))
                                        i += 1
                                    if self._1ll11ll11_opy_[self._1l_opy_]['section'] == 'system' and self.l111l1l111l_opy_ and l1l11ll1l1_opy_.l1llll1l1ll_opy_ in l1l1l11llll_opy_ and self._1ll11ll11_opy_[self._1l_opy_]['edit_mode'] in ['read', 'expert']:
                                        l111l1lll1l_opy_(self.l111ll1llll_opy_(l11l11l1l11_opy_.l1l1ll1l1l_opy_), l11l11l1l11_opy_.l1llll1l11l_opy_)
                                    elif self._1ll11ll11_opy_[self._1l_opy_]['section'] == 'number' and self.l111l1l111l_opy_ and (l1l11ll1l1_opy_.l1llll1l1ll_opy_ - 1) % int(self._1ll11ll11_opy_[self._1l_opy_]['measures_per_section']) == 0 and self._1ll11ll11_opy_[self._1l_opy_]['edit_mode'] in ['read', 'expert']:
                                        l111l1lll1l_opy_(self.l111ll1llll_opy_(l11l11l1l11_opy_.l1l1ll1l1l_opy_), l11l11l1l11_opy_.l1llll1l11l_opy_)
                                    elif l11l11l1l11_opy_.l1llll1l11l_opy_ == 1:
                                        if abs(l11ll11l1ll_opy_  - l11ll1lll11_opy_) >4 or (abs(l11ll11l1ll_opy_ - l11ll1lll11_opy_) >2 and l11l1lll11l_opy_ != l111l111l1l_opy_):
                                            l111l1lll1l_opy_(self.l111ll1llll_opy_(l11l11l1l11_opy_.l1l1ll1l1l_opy_), l11l11l1l11_opy_.l1llll1l11l_opy_)
                                    elif l11l11l1l11_opy_.l1llll1l11l_opy_ == 2:
                                        if abs(l111lll1l1l_opy_ - l11l1ll1l1l_opy_) >4 or (abs(l111lll1l1l_opy_ - l11l1ll1l1l_opy_) >2 and l11l11l1lll_opy_ != l11l1l11l11_opy_):
                                            l111l1lll1l_opy_(self.l111ll1llll_opy_(l11l11l1l11_opy_.l1l1ll1l1l_opy_), l11l11l1l11_opy_.l1llll1l11l_opy_)
                                    elif l11l11l1l11_opy_.l1llll1l11l_opy_ == 3:
                                        if abs(l111l1lll11_opy_ - l11l1l11ll1_opy_) >4 or (abs(l111l1lll11_opy_ - l11l1l11ll1_opy_) >2 and l11l1l11l1l_opy_ != l111lll11ll_opy_):
                                            l111l1lll1l_opy_(self.l111ll1llll_opy_(l11l11l1l11_opy_.l1l1ll1l1l_opy_), l11l11l1l11_opy_.l1llll1l11l_opy_)
                                    l111l1lll1l_opy_(self.l111l1l1ll1_opy_(l11l11l1l11_opy_.step, l11l11l1l11_opy_.type, l11l11l1l11_opy_.l1l111l1111_opy_) + self.l11l1llll11_opy_(l11l11l1l11_opy_.dot) + self.l11ll11lll1_opy_(l11l11l1l11_opy_.l11ll1ll1_opy_) + self.l11lll111ll_opy_(l11l11l1l11_opy_.l1llll1llll_opy_), l11l11l1l11_opy_.l1llll1l11l_opy_)
                                    l1111ll11ll_opy_ = l11l11l1l11_opy_.text
                                    if l11l11l1l11_opy_.l1l1ll1l1l_opy_ !=100:
                                        if l11l11l1l11_opy_.l1llll1l11l_opy_ == 1:
                                            l111l111l1l_opy_ = l11l11l1l11_opy_.l1l1ll1l1l_opy_
                                            l11ll1lll11_opy_ = l11l11l1l11_opy_.l11lll11ll1_opy_
                                        elif l11l11l1l11_opy_.l1llll1l11l_opy_ == 2:
                                            l11l1l11l11_opy_ = l11l11l1l11_opy_.l1l1ll1l1l_opy_
                                            l11l1ll1l1l_opy_ = l11l11l1l11_opy_.l11lll11ll1_opy_
                                        elif l11l11l1l11_opy_.l1llll1l11l_opy_ == 3:
                                            l111lll11ll_opy_ = l11l11l1l11_opy_.l1l1ll1l1l_opy_
                                            l11l1l11ll1_opy_ = l11l11l1l11_opy_.l11lll11ll1_opy_
                                else:
                                    interval = abs(l11l11l1l11_opy_.l11lll11ll1_opy_ - l11lll1l1ll_opy_)
                                    if interval == 0:
                                        l111lll11_opy_ = self.l111ll1llll_opy_(l11l11l1l11_opy_.l1l1ll1l1l_opy_)
                                    else:
                                        l111lll11_opy_ = ""
                                    l11ll1ll1l1_opy_ = interval
                                    while l11ll1ll1l1_opy_ >7:
                                        l11ll1ll1l1_opy_ -=7
                                        l111lll11_opy_ = self.l111ll1llll_opy_(l11l11l1l11_opy_.l1l1ll1l1l_opy_)
                                    if l11l11l1l11_opy_.l1l1lll1l_opy_ == "natural":
                                        l111l1lll1l_opy_(self.l111lll11l1_opy_(l111ll1l1_opy_.l1l11l11lll_opy_.l1l11l1ll11_opy_), l11l11l1l11_opy_.l1llll1l11l_opy_)
                                    if (l11l11l1l11_opy_.step, l11l11l1l11_opy_.l11lll11_opy_) not in l111lll1lll_opy_[l1ll111l_opy_] and (l11l11l1l11_opy_.step, l11l11l1l11_opy_.l11lll11_opy_) not in l11l11l_opy_:
                                        l111l1lll1l_opy_(self.l111lll11l1_opy_(l11l11l1l11_opy_.l11lll11_opy_), l11l11l1l11_opy_.l1llll1l11l_opy_)
                                    for l11lll11_opy_ in l111lll1lll_opy_[l1ll111l_opy_]:
                                        if l11lll11_opy_[0] == l11l11l1l11_opy_.step and l11lll11_opy_[1] != l11l11l1l11_opy_.l11lll11_opy_:
                                            l11l11l_opy_.append((l11l11l1l11_opy_.step, l11l11l1l11_opy_.l11lll11_opy_))
                                    if l11l11l1l11_opy_.l11lll11_opy_ != "no" and (l11l11l1l11_opy_.step, l11l11l1l11_opy_.l11lll11_opy_) not in l111lll1lll_opy_[l1ll111l_opy_] and (l11l11l1l11_opy_.step, l11l11l1l11_opy_.l11lll11_opy_) not in l11l11l_opy_:
                                        l11l11l_opy_.append((l11l11l1l11_opy_.step, l11l11l1l11_opy_.l11lll11_opy_))
                                    i = 0
                                    for l111lllll1l_opy_ in l11l11l_opy_:
                                        if l111lllll1l_opy_[0] == l11l11l1l11_opy_.step and l111lllll1l_opy_[1] != l11l11l1l11_opy_.l11lll11_opy_:
                                            del l11l11l_opy_[i]
                                            l11l11l_opy_.append((l11l11l1l11_opy_.step, l11l11l1l11_opy_.l11lll11_opy_))
                                        i += 1
                                    l111l1lll1l_opy_(l111lll11_opy_ + self.l11l1111l11_opy_(l11ll1ll1l1_opy_) + self.l11ll11lll1_opy_(l11l11l1l11_opy_.l11ll1ll1_opy_) + self.l11lll111ll_opy_(l11l11l1l11_opy_.l1llll1llll_opy_), l11l11l1l11_opy_.l1llll1l11l_opy_)
                                    l111l1lll1l_opy_(self.l111l1ll11l_opy_(l1111ll11ll_opy_), l11l11l1l11_opy_.l1llll1l11l_opy_)
                                    if l111l1ll1ll_opy_:
                                        l111l1lll1l_opy_(self.l111ll11111_opy_(), event.l1llll1l11l_opy_)
                                        l111l1ll1ll_opy_ = False
                            self.l11l1llll1l_opy_.clear()
                            self.l11ll11ll11_opy_.clear()
                            self.l111l1l111l_opy_ = False
                        if event.t == "note" and event.l1ll1l1ll1l_opy_:
                            l111l1lll1l_opy_(self.l111ll11lll_opy_(), event.l1llll1l11l_opy_)
                        if event.t == "note" and event.l1l1l1l11l1_opy_ and event.l1l11111ll1_opy_ == 0:
                            l111l1lll1l_opy_(self.l111ll11111_opy_(), event.l1llll1l11l_opy_)
                            print("passé 1")
                        if event.t == "note" and event.l1l1l1l11l1_opy_ and event.l1l11111ll1_opy_ == 1:
                            l111l1ll1ll_opy_ = True
                            print("passé 2")
                        if event.t == "print" and event.l1l1l11llll_opy_ == "yes":
                            l1l1l11llll_opy_.append(l1l11ll1l1_opy_.l1llll1l1ll_opy_)
                        if event.t == "karaoke":
                            l111l1lll1l_opy_(self.l11l1ll1lll_opy_(event.l1llll11l1_opy_), 1)
                        if event.t == "sound":
                            if event.l1l1l111ll1_opy_ != "no":
                                l111l1lll1l_opy_(self.l11ll1l1l1l_opy_(event.l1l1l111ll1_opy_), 1)
                    l1111ll11l1_opy_.append([l11l11lll11_opy_, l1111ll1lll_opy_, l11lll111l1_opy_, self.l11l1l1l111_opy_])
                self.l11l1lllll1_opy_.append((l1111ll11l1_opy_, l1l1l11llll_opy_, self._111ll1l1l1_opy_))
                if self._1ll11ll11_opy_[self._1l_opy_]['view'] == 'by_part' or self._1ll11ll11_opy_[self._1l_opy_]['section'] == 'total_part' or self._1ll11ll11_opy_[self._1l_opy_]['edit_mode'] in ['edit', 'listen']:
                    l111l1l11ll_opy_()
                l11ll1l11l1_opy_ +=1
                self.l111ll11l1l_opy_ = False
        if (self._1ll11ll11_opy_[self._1l_opy_]['view'] == 'by_section' and self._1ll11ll11_opy_[self._1l_opy_]['section'] != 'total_part') and self._1ll11ll11_opy_[self._1l_opy_]['edit_mode'] not in ['edit', 'listen']:
            l11l11l11ll_opy_()
        l11ll1111ll_opy_ = sorted(self.l11ll11ll1l_opy_, key = lambda l111ll111l1_opy_: l111ll111l1_opy_[0])
        for item in l11ll1111ll_opy_:
            self._1llll1l111_opy_(item[1])
        return self._1lll11lll_opy_