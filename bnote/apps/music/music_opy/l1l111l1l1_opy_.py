"""
Copyright (c)2021 eurobraille
This software is the proprietary of eurobraille and may not be copied,
distributed, published,or disclosed without express prior written permission.
"""
from .l1lll1l1ll_opy_ import *
import re
from .l11l11l1l_opy_ import *
import time
class l1l1llllll_opy_:
    def __init__(self, lou, l1ll11l1ll_opy_, text, settings):
        self.lou = lou
        self._1lll1ll1_opy_ = l1ll11l1ll_opy_
        self.l1ll1111l1_opy_ = list()
        self.l1ll1l1l1l_opy_ = list()
        self._1l1l1ll11_opy_ = text
        (self._1ll11ll11_opy_, self._1l_opy_) = settings
        self._parts = 1 # l1l1ll11ll_opy_ of parts in the l1ll11l1ll_opy_
        self._1ll111_opy_ = 1
        self._1l1l1l1l_opy_ = 0
        self._1lllllll1_opy_ = False # l1ll1l_opy_ to l1lll111ll_opy_ how to insert self._1l1l1l111_opy_, key, time, l1ll11l1_opy_ l1l11l1l_opy_ l1lll1l111_opy_ l1l11ll1l1_opy_-l1l1ll1l_opy_
        self._1lllll1ll_opy_ = False # l1ll1l_opy_ to l1lll111ll_opy_ how to insert l1l1ll11ll_opy_, title
        self._1ll1l1ll_opy_ = [] # list of l1llll_opy_ in l11ll111l_opy_ part
        self._111l1l_opy_ = 4
        self._1ll11111_opy_ = list() # list of l111l111l_opy_ in l11ll111l_opy_ part
        self._1l11l11ll_opy_ = self._111l1l_opy_
        self._1ll11l11_opy_ = [] # list of ll_opy_ in l11ll111l_opy_ part l1ll1l_opy_ for l111111ll_opy_
        self._1l11lll11_opy_ = "" # l1ll1l_opy_ for l111111ll_opy_
        self._1l1l1lll_opy_ = [] # list of l1111l1l_opy_ in l11ll111l_opy_ part l1ll1l_opy_ for l111111ll_opy_
        self._111_opy_ = "" # l1ll1l_opy_ for l111111ll_opy_
        self._1l111l11_opy_ = [] # list of braille l1l1l1l11l_opy_ parts, l11ll111l_opy_ symbol of braille part l11ll1ll_opy_ l111ll1ll_opy_ l1lllll1l1_opy_ times in the braille parts l11l1lll1_opy_ l11l11l11_opy_ be used l1ll1l1lll_opy_ l11ll111_opy_ in the l1ll11l1ll_opy_ l111ll11l_opy_
        self._1lll1lll_opy_ = self._1ll11ll11_opy_[self._1l_opy_]['ascending_chords']
        self._111lll1_opy_ = 0 # key signature of l1lllll1l_opy_ or l111111l_opy_
        self._1ll1ll1_opy_ = False # b14 single note l1ll1l1_opy_ that l11ll1ll_opy_ l111ll1ll_opy_ l1lll1_opy_ l1l1l111ll_opy_, l111ll111_opy_ l1lll1_opy_ l11ll_opy_
        self._111llll1_opy_ = "no" # l11ll1ll_opy_ be no, continue or stop. b14 + b14 4 or l1l111ll1_opy_ note l1ll1l1_opy_ that l11ll1ll_opy_ l111ll1ll_opy_ l1lll1_opy_ l1l1l111ll_opy_ l111ll111_opy_ l1lll1_opy_ l11ll_opy_
        self._1llll1lll_opy_ = "no" # l11ll1ll_opy_ be no, start or continue. b56 + b12, b45 + b23 4 or l1l111ll1_opy_ note l1ll1l1_opy_ that l11ll1ll_opy_ l111ll1ll_opy_ l1lll1_opy_ l11ll_opy_
        self._1l11l11l_opy_ = ["0", "0", "0"] # l1l1ll11ll_opy_ l1l1llll_opy_ to l11ll111l_opy_ l1l11ll1l_opy_ type, index 0 for single, 1 for l1l1l1l1_opy_, 2 for l11llll11_opy_
        self._1l1l1111_opy_ = False # l1l1l_opy_ that l11ll1ll_opy_ l11l11l1_opy_ l1ll1lll_opy_ or l1lll1_opy_ l11ll_opy_
        self.l1l1l_opy_ = list()
        self._1llll1l1l_opy_ = 4
        self._1l111l111_opy_ = 4
        self._11111_opy_ = False
        self._1l1lllll1_opy_ = False
        self.l1l11l11l1_opy_ = False
        self.l1ll1l1l11_opy_ = {}
        self.l1l11l111l_opy_ = "no"
        self._1lll11lll_opy_ = None
        self.l1ll1111ll_opy_ = 0
        self.l11l1l1_opy_ = False
        self.l11l11l_opy_ = []
    def l111l1l1_opy_(self, braille):
        """ Converts a braille string from dots to text
        the braille string can be in grade0 or in grade1, depending on the corresponding parametter"""
        if self._1ll11ll11_opy_[self._1l_opy_]["braille_type"] == 'dot-8':
            return self.lou.to_text_8(braille)
        else:
            return self.lou.l1111ll_opy_(self.lou.to_text_8(braille))[0]
    def l11l111ll_opy_(self, text):
        """ Converts a string from text to braille"""
        return self.lou.to_dots_8(text)
    def convert(self):
        """ Converts all the braille text to the model"""
        t1 = time.time()
        self.l1ll1l1ll1_opy_()
        self._1lll11lll_opy_ = l1l11ll1_opy_()
        self.l1ll1l1l1_opy_()
        self.l1ll1ll111_opy_()
        self.l111lllll_opy_()
        self.l111l11l1_opy_()
        for block in self.l1111ll11_opy_:
            if block in l1llll11_opy_ or block[0:2] == b56 + b23 or (block[0] == NumeralPrefix and block[1] not in braille_low_numeral_dict) or b2356 + b3456 in block or b2356 + b6 + b3456 in block or (block[0] == b2356 and block[-1] == b2356) or (block[0:2] == b345 + b345 and block[-1] == b3):
                self.l1ll1l1l_opy_(block, self._1lll11lll_opy_)
            else:
                self.l11l1111l_opy_(block, self._1lll11lll_opy_)
        self.l1ll1lll11_opy_()
        l111l1l1l_opy_ = time.time()
        print("temps braille to model", l111l1l1l_opy_ - t1)
        return self._1lll11lll_opy_
    def l1ll1l1ll1_opy_(self):
        self.l1111ll11_opy_ = list()
        p = re.compile("  *")
        for line in self._1l1l1ll11_opy_:
            _1ll1l111l_opy_ = p.sub(" ", line)
            l1l1l1l1ll_opy_ = _1ll1l111l_opy_.strip()
            if l1l1l1l1ll_opy_ != "":
                l11lll1_opy_ = self.l11l111ll_opy_(l1l1l1l1ll_opy_)
                l11lll1ll_opy_=l11lll1_opy_.split("\u2800")
                for l1111l_opy_ in l11lll1ll_opy_:
                    l1l111ll11_opy_ = l1111l_opy_
                    if l1l111ll11_opy_[-1:] == "\n":
                        l1l111llll_opy_ = l1l111ll11_opy_[0:-1]
                    else:
                        l1l111llll_opy_ = l1l111ll11_opy_
                    self.l1111ll11_opy_.append(l1l111llll_opy_)
    def l1ll1l1l1_opy_(self):
        for l1l111llll_opy_ in self.l1111ll11_opy_:
            if (l1l111llll_opy_ in l1llll1l1_opy_ or l1l111llll_opy_[0:4] == b56 + b23 + b23 + b1234) and l1l111llll_opy_ not in self._1l111l11_opy_:
                self._1l111l11_opy_.append(l1l111llll_opy_)
    def l1ll1ll111_opy_(self):
        l1l11l1111_opy_ = l1l1ll111l_opy_()
        self._1lll11lll_opy_.l11l111_opy_(l1l11l1111_opy_)
        l1l11l1ll1_opy_ = 0
        for part in self._1l111l11_opy_:
            l1l11l1ll1_opy_ += 1
            found = False
            (l1l11lll1_opy_, l1lll1l1l1_opy_, l1l11l1l11_opy_, l1lll_opy_, l1ll1ll1l1_opy_, l1l111ll_opy_, l11ll11l_opy_, l1ll1l11_opy_) = l1l1l1l_opy_.get(part, (None, None, None, None, None, None, None, None))
            for element in self._1lll1ll1_opy_.l1l11ll_opy_:
                if element.t == "part-list":
                    for l1lll1111l_opy_ in element.l1ll_opy_:
                        if (self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'name' and self.l111l1l1_opy_(part[4:]) == l1lll1111l_opy_.l1lll1l1l1_opy_) or (self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'abbreviation' and self.l111l1l1_opy_(part[4:]) == l1lll1111l_opy_.l1l11l1l11_opy_) or (l1l11lll1_opy_ and l1lll1l1l1_opy_ == l1lll1111l_opy_.l1lll1l1l1_opy_):
                            found = True
                            l1l11l1111_opy_.l1l1l11ll1_opy_(l1lll1111l_opy_)
                            l1lll1111l_opy_.l1l1lll11l_opy_("P" + str(l1l11l1ll1_opy_))
                            l1l1l11_opy_ = l1ll11l11l_opy_()
                            self._1lll11lll_opy_.l11l111_opy_(l1l1l11_opy_)
                            l1l1l11_opy_.l1l1lll11l_opy_("P" + str(l1l11l1ll1_opy_))
                            l1l1l11_opy_.l1l11llll1_opy_(l1lll1111l_opy_.l1lll1l1l1_opy_)
                            l1l1l11_opy_.l11l1l1l_opy_(l1lll1111l_opy_.l1l11l1l11_opy_)
                            l1l11ll1l1_opy_ = l1l1l11l_opy_()
                            l1l1l11_opy_.l1ll1l11ll_opy_(l1l11ll1l1_opy_)
                            l1l11ll1l1_opy_.l111l1ll_opy_(1)
                            self._1ll1l1ll_opy_.append([l1l11l1ll1_opy_ - 1, 0])
                            self._1ll11111_opy_.append(self._111l1l_opy_)
                            self._1ll11l11_opy_.append("")
            if not found:
                if self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'name' and part[:4] == "".join([b56, b23, b23, b1234]):
                    l1l11l1111_opy_.l1l1l11ll1_opy_(self.l1l11l1l1_opy_(l1l11l1ll1_opy_, "no", l111l11ll_opy_, l11111l_opy_, l1lll1l1l_opy_, l1llllll1l_opy_, l11l1l11_opy_, l1lllllll_opy_, self.l111l1l1_opy_(part[4:])))
                elif self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'abbreviation' and part[:4] == "".join([b56, b23, b23, b1234]):
                    l1l11l1111_opy_.l1l1l11ll1_opy_(self.l1l11l1l1_opy_(l1l11l1ll1_opy_, l1111l1_opy_, "no", l11111l_opy_, l1lll1l1l_opy_, l1llllll1l_opy_, l11l1l11_opy_, l1lllllll_opy_, self.l111l1l1_opy_(part[4:])))
                elif l1l11lll1_opy_:
                    l1l11l1111_opy_.l1l1l11ll1_opy_(self.l1l11l1l1_opy_(l1l11l1ll1_opy_, l1lll1l1l1_opy_, l1l11l1l11_opy_, l1lll_opy_, l1ll1ll1l1_opy_, l1l111ll_opy_, l11ll11l_opy_, l1ll1l11_opy_))
        if l1l11l1ll1_opy_ == 0:
            l1l11l1111_opy_.l1l1l11ll1_opy_(self.l1l11l1l1_opy_(l1l11l1ll1_opy_ + 1, l1111l1_opy_, l111l11ll_opy_, l11111l_opy_, l1lll1l1l_opy_, l1llllll1l_opy_, l11l1l11_opy_, l1lllllll_opy_))
            self._1ll1l1ll_opy_.append([0, 0])
        else:
            self._parts = l1l11l1ll1_opy_
    def l1l11l1l1_opy_(self, l1l11l1ll1_opy_, l1lll1l1l1_opy_, l1l11l1l11_opy_, l1lll_opy_, l1ll1ll1l1_opy_, l1l111ll_opy_, l11ll11l_opy_, l1ll1l11_opy_, l1lll1ll_opy_="no"):
        l1l11l_opy_ = l1l1ll11l_opy_()
        l1l11l_opy_.l1l1lll11l_opy_("P" + str(l1l11l1ll1_opy_))
        if self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'name' and l1lll1ll_opy_ != "no":
            l1l11l_opy_.l1l11llll1_opy_(l1lll1ll_opy_)
            l1l11l_opy_.l11l1l1l_opy_(l111l11ll_opy_)
        elif self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'abbreviation' and l1lll1ll_opy_ != "no":
            l1l11l_opy_.l11l1l1l_opy_(l1lll1ll_opy_)
            l1l11l_opy_.l1l11llll1_opy_(l1111l1_opy_)
        if l1lll1l1l1_opy_ != "no":
            l1l11l_opy_.l1l11llll1_opy_(l1lll1l1l1_opy_)
        if l1l11l1l11_opy_ != "no":
            l1l11l_opy_.l11l1l1l_opy_(l1l11l1l11_opy_)
        l1l11l_opy_.l1111l1l1_opy_("P" + str(l1l11l1ll1_opy_) + "-I" + str(l1l11l1ll1_opy_))
        l1l11l_opy_.l1lll1l_opy_(l1lll_opy_)
        l1l11l_opy_.l1llll1l11_opy_("P" + str(l1l11l1ll1_opy_) + "-I" + str(l1l11l1ll1_opy_))
        l1l11l_opy_.l1lll1l11_opy_("1")
        l1l11l_opy_.l1llllll_opy_("P" + str(l1l11l1ll1_opy_) + "-I" + str(l1l11l1ll1_opy_))
        l1l11l_opy_.l1l1l1ll_opy_(str(l1lll11l1_opy_[l1l11l1ll1_opy_ % 15]))
        l1l11l_opy_.l11l1l11l_opy_(l1ll1ll1l1_opy_)
        l1l11l_opy_.l1ll1ll11l_opy_(l1l111ll_opy_)
        l1l11l_opy_.l1l11111_opy_(l11ll11l_opy_)
        l1l11l_opy_.l11l1ll11_opy_(l1ll1l11_opy_)
        part = l1ll11l11l_opy_()
        self._1lll11lll_opy_.l11l111_opy_(part)
        part.l1l1lll11l_opy_("P" + str(l1l11l1ll1_opy_))
        part.l1l11llll1_opy_(l1l11l_opy_.l1lll1l1l1_opy_)
        part.l11l1l1l_opy_(l1l11l_opy_.l1l11l1l11_opy_)
        l1l11ll1l1_opy_ = l1l1l11l_opy_()
        part.l1ll1l11ll_opy_(l1l11ll1l1_opy_)
        l1l11ll1l1_opy_.l111l1ll_opy_(1)
        self._1ll1l1ll_opy_.append([l1l11l1ll1_opy_ - 1, 0])
        self._1ll11111_opy_.append(self._111l1l_opy_)
        self._1ll11l11_opy_.append("")
        return l1l11l_opy_
    def l111lllll_opy_(self):
        def l11l1_opy_(l1ll111l_opy_, a, b, c):
            l1ll1llll1_opy_ = l1l1llll1l_opy_()
            l1ll1llll1_opy_.l1lll11_opy_(l1ll111l_opy_)
            l11l1ll1l_opy_.l11l111_opy_(l1ll1llll1_opy_)
        def l111llll_opy_(l1ll1l111_opy_, l111l1ll1_opy_, symbol, l1lll11ll_opy_):
            l1llll111l_opy_ = l1l1l1l1l1_opy_()
            l1llll111l_opy_.l1l1l111_opy_(l1ll1l111_opy_)
            l1llll111l_opy_.l1l11l1lll_opy_(l111l1ll1_opy_)
            l1llll111l_opy_.l1lll1ll11_opy_(symbol)
            l11l1ll1l_opy_.l11l111_opy_(l1llll111l_opy_)
            self._1llll1l1l_opy_ = l1ll1l111_opy_
            self._1l111l111_opy_ = l111l1ll1_opy_
        l1ll1ll1ll_opy_ = {
            b16: (l11l1_opy_, "0", None, None, None),
            b146: (l11l1_opy_, "1", None, None, None),
            b146 + b146: (l11l1_opy_, "2", None, None, None),
            b146 + b146 + b146: (l11l1_opy_, "3", None, None, None),
            b3456 + b145 + b146: (l11l1_opy_, "4", None, None, None),
            b3456 + b15 + b146: (l11l1_opy_, "5", None, None, None),
            b3456 + b124 + b146: (l11l1_opy_, "6", None, None, None),
            b3456 + b1245 + b146: (l11l1_opy_, "7", None, None, None),
            b126: (l11l1_opy_, "-1", None, None, None),
            b126 + b126: (l11l1_opy_, "-2", None, None, None),
            b126 + b126 + b126: (l11l1_opy_, "-3", None, None, None),
            b3456 + b145 + b126: (l11l1_opy_, "-4", None, None, None),
            b3456 + b15 + b126: (l11l1_opy_, "-5", None, None, None),
            b3456 + b124 + b126: (l11l1_opy_, "-6", None, None, None),
            b3456 + b1245 + b126: (l11l1_opy_, "-7", None, None, None),
            b16 + b146: (l11l1_opy_, "1", None, None, None),
            b16 + b16 + b146: (l11l1_opy_, "1", None, None, None),
            b16 + b16 + b16 + b146: (l11l1_opy_, "1", None, None, None),
            b3456 + b145 + b16 + b146: (l11l1_opy_, "1", None, None, None),
            b3456 + b15 + b16 + b146: (l11l1_opy_, "1", None, None, None),
            b3456 + b124 + b16 + b146: (l11l1_opy_, "1", None, None, None),
            b16 + b126: (l11l1_opy_, "-1", None, None, None),
            b16 + b16 + b126: (l11l1_opy_, "-1", None, None, None),
            b16 + b16 + b16 + b126: (l11l1_opy_, "-1", None, None, None),
            b3456 + b145 + b16 + b126: (l11l1_opy_, "-1", None, None, None),
            b3456 + b15 + b16 + b126: (l11l1_opy_, "-1", None, None, None),
            b3456 + b124 + b16 + b126: (l11l1_opy_, "-1", None, None, None),
            b16 + b146 + b146: (l11l1_opy_, "2", None, None, None),
            b16 + b16 + b146 + b146: (l11l1_opy_, "2", None, None, None),
            b16 + b16 + b16 + b146 + b146: (l11l1_opy_, "2", None, None, None),
            b3456 + b145 + b16 + b146 + b146: (l11l1_opy_, "2", None, None, None),
            b3456 + b15 + b16 + b146 + b146: (l11l1_opy_, "2", None, None, None),
            b16 + b126 + b126: (l11l1_opy_, "-2", None, None, None),
            b16 + b16 + b126 + b126: (l11l1_opy_, "-2", None, None, None),
            b16 + b16 + b16 + b126 + b126: (l11l1_opy_, "-2", None, None, None),
            b3456 + b145 + b16 + b126 + b126: (l11l1_opy_, "-2", None, None, None),
            b3456 + b15 + b16 + b126 + b126: (l11l1_opy_, "-2", None, None, None),
            b16 + b146 + b146 + b146: (l11l1_opy_, "3", None, None, None),
            b16 + b16 + b146 + b146 + b146: (l11l1_opy_, "3", None, None, None),
            b16 + b16 + b16 + b146 + b146 + b146: (l11l1_opy_, "3", None, None, None),
            b3456 + b145 + b16 + b146 + b146 + b146: (l11l1_opy_, "3", None, None, None),
            b16 + b126 + b126 + b126: (l11l1_opy_, "-3", None, None, None),
            b16 + b16 + b126 + b126 + b126: (l11l1_opy_, "-3", None, None, None),
            b16 + b16 + b16 + b126 + b126 + b126: (l11l1_opy_, "-3", None, None, None),
            b3456 + b145 + b16 + b126 + b126 + b126: (l11l1_opy_, "-3", None, None, None),
            b16 + b3456 + b145 + b146: (l11l1_opy_, "4", None, None, None),
            b16 + b16 + b3456 + b145 + b146: (l11l1_opy_, "4", None, None, None),
            b16 + b16 + b16 + b3456 + b145 + b146: (l11l1_opy_, "4", None, None, None),
            b16 + b3456 + b145 + b126: (l11l1_opy_, "-4", None, None, None),
            b16 + b16 + b3456 + b145 + b126: (l11l1_opy_, "-4", None, None, None),
            b16 + b16 + b16 + b3456 + b145 + b126: (l11l1_opy_, "-4", None, None, None),
            b16 + b3456 + b15 + b146: (l11l1_opy_, "5", None, None, None),
            b16 + b16 + b3456 + b15 + b146: (l11l1_opy_, "5", None, None, None),
            b16 + b3456 + b15 + b126: (l11l1_opy_, "-5", None, None, None),
            b16 + b16 + b3456 + b15 + b126: (l11l1_opy_, "-5", None, None, None),
            b16 + b3456 + b124 + b146: (l11l1_opy_, "6", None, None, None),
            b16 + b3456 + b124 + b126: (l11l1_opy_, "-6", None, None, None),
            b46 + b14: (l111llll_opy_, "4", "4", "common", None),
            b456 + b14: (l111llll_opy_, "2", "2", "cut", None)
        }
        l1llllll11_opy_ = False
        l111ll11_opy_ = False
        l11lll111_opy_ = False
        l1_opy_ = False
        l1ll111l1l_opy_ = list()
        for l1l111llll_opy_ in self.l1111ll11_opy_:
            if l1l111llll_opy_ in self._1l111l11_opy_:
                l111ll11_opy_ = True
            if l1l111llll_opy_ in l1l1l111l1_opy_:
                l11lll111_opy_ = True
            if l1l111llll_opy_[0] == NumeralPrefix:
                l1lll11l_opy_ = l11l1llll_opy_ = ""
                for char in l1l111llll_opy_[1:]:
                    if char in braille_high_numeral_dict:
                        l1lll11l_opy_ += braille_high_to_numeral(char)
                    if char in braille_low_numeral_dict:
                        l11l1llll_opy_ += braille_low_to_numeral(char)
                if l11l1llll_opy_ != "":
                    l1_opy_ = True
            if (l11lll111_opy_ or l1_opy_) and not l111ll11_opy_ and self._1l111l11_opy_ != []:
                l1llllll11_opy_ = True
                l1ll111l1l_opy_.append(l1l111llll_opy_)
            if l111ll11_opy_:
                break
        if l1llllll11_opy_:
            l11l1ll1l_opy_ = l1lll11ll1_opy_()
        for l1l111llll_opy_ in l1ll111l1l_opy_:
            (l1111l11_opy_, sign, line, l11l1ll_opy_, braille) = l1ll1ll1ll_opy_.get(l1l111llll_opy_, (None, None, None, None, None))
            if l1111l11_opy_:
                l1111l11_opy_(sign, line, l11l1ll_opy_, braille)
            if l1l111llll_opy_[0] == NumeralPrefix:
                l1lll11l_opy_ = l11l1llll_opy_ = ""
                for char in l1l111llll_opy_[1:]:
                    if char in braille_high_numeral_dict:
                        l1lll11l_opy_ += braille_high_to_numeral(char)
                    if char in braille_low_numeral_dict:
                        l11l1llll_opy_ += braille_low_to_numeral(char)
                if l11l1llll_opy_ != "":
                    l111llll_opy_(l1lll11l_opy_, l11l1llll_opy_, "no", "no")
        if l1llllll11_opy_:
            self._1lll11lll_opy_.l1l11ll_opy_.insert(0, l11l1ll1l_opy_)
    def l111l11l1_opy_(self):
        l1l11ll11l_opy_ = 8192
        l1lll111l_opy_ = False
        l1lll1l1_opy_ = []
        for l1l111llll_opy_ in self.l1111ll11_opy_:
            if l1l111llll_opy_ not in l1llll11_opy_:
                if l1l111llll_opy_[0:2] != b56 + b23 and l1l111llll_opy_[0] != NumeralPrefix and b2356 + b3456 not in l1l111llll_opy_ and b2356 + b6 + b3456 not in l1l111llll_opy_ and not (l1l111llll_opy_[0] == b2356 and l1l111llll_opy_[-1] == b2356) and not (l1l111llll_opy_[0:2] == b345 + b345 and l1l111llll_opy_[-1] == b3):
                    l111l1l11_opy_ = l1l111llll_opy_
                    for element in l1l1lll_opy_:
                        if element in l111l1l11_opy_:
                            l1l11llll_opy_ = l111l1l11_opy_.replace(element, l1l1lll_opy_[element])
                            l111l1l11_opy_ = l1l11llll_opy_
                    l11ll1lll_opy_ = l111l1l11_opy_.split("·")
                    for content in l11ll1lll_opy_:
                        if content in l111lll1l_opy_:
                            value = l1l111111_opy_[l111lll1l_opy_[content]]
                            if value < l1l11ll11l_opy_:
                                l1l11ll11l_opy_ = value
                        if content == "dot" and not l1lll111l_opy_:
                            l1l11ll11l_opy_ = l1l11ll11l_opy_ / 2
                            l1lll111l_opy_ = True
                        if content in ["triplet", "group3", "triplet_bloc"] and (3, 2) not in l1lll1l1_opy_:
                            l1lll1l1_opy_.append((3, 2))
                        if content == "group2":
                            l1lll1l1_opy_.append(2, 3)
                        if content == "group4":
                            l1lll1l1_opy_.append(4, 3)
                        if content == "group5":
                            l1lll1l1_opy_.append(5, 4)
                        if content == "group6":
                            l1lll1l1_opy_.append(6, 4)
                        if content == "group7":
                            l1lll1l1_opy_.append(7, 6)
                        if content == "group8":
                            l1lll1l1_opy_.append(8, 6)
                        if content == "group9":
                            l1lll1l1_opy_.append(9, 8)
        l1lll1llll_opy_ = 1
        for l1ll11l111_opy_ in l1lll1l1_opy_:
            l1lll1llll_opy_ *= l1ll11l111_opy_[0]
        self._1l1l1l111_opy_ = int(256 / l1l11ll11l_opy_) * l1lll1llll_opy_
        if self._1l1l1l111_opy_ < 1:
            self._1l1l1l111_opy_ = 1
        l11111ll_opy_ = l1ll11ll1_opy_()
        l11111ll_opy_.l11l_opy_(str(self._1l1l1l111_opy_))
        l111l111_opy_ = l1l1l1llll_opy_()
        l111l111_opy_.l11l111_opy_(l11111ll_opy_)
        self._1lll11lll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[0].l11l111_opy_(l111l111_opy_)
    def l1lll111_opy_(self, l1l111llll_opy_):
        self._111lll1_opy_ = 0
        self._11111_opy_ = False
        self._1l1lllll1_opy_ = False
        self._1lllllll1_opy_ = False
        self._1ll111_opy_ = self._1l111l11_opy_.index(l1l111llll_opy_) + 1
        self._1l1l1l1l_opy_ = self._1ll1l1ll_opy_[self._1ll111_opy_ - 1][1]
        self._1l11l11ll_opy_ = self._111l1l_opy_
        self._1ll11111_opy_[self._1ll111_opy_ - 1] = self._111l1l_opy_
        self._1l11lll11_opy_ = ""
        self._1ll11l11_opy_[self._1ll111_opy_ - 1] = ""
        self._1lll1lll_opy_ = self._1ll11ll11_opy_[self._1l_opy_]['ascending_chords']
        if l1l111llll_opy_ in l1lllll11l_opy_:
            self._1lll1lll_opy_ = False
            l1lll111l1_opy_ = 0
            for element in self._1lll11lll_opy_.l1l11ll_opy_:
                if element.t == "part-list":
                    self._1lll11lll_opy_.l1l11ll_opy_[l1lll111l1_opy_].l1ll_opy_[self._1ll111_opy_ - 1].l11l1ll11_opy_("-1")
                l1lll111l1_opy_ += 1
        elif l1l111llll_opy_ in l1ll1ll11_opy_:
            self._1lll1lll_opy_ = True
            l1lll111l1_opy_ = 0
            for element in self._1lll11lll_opy_.l1l11ll_opy_:
                if element.t == "part-list":
                    self._1lll11lll_opy_.l1l11ll_opy_[l1lll111l1_opy_].l1ll_opy_[self._1ll111_opy_ - 1].l11l1ll11_opy_("1")
                l1lll111l1_opy_ += 1
    def _1llll11ll_opy_(self, l1lll1111l_opy_, l1l111llll_opy_) -> bool:
        l1l1ll1lll_opy_ = l1l111llll_opy_[6:l1l111llll_opy_.index(b25)]
        return (
            (self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'name'
                and (l1lll1111l_opy_.l1lll1l1l1_opy_ == self.l111l1l1_opy_(l1l1ll1lll_opy_)
                    or (l1l1ll1lll_opy_ in l1llll1l1_opy_ and l1llll1l1_opy_[l1l1ll1lll_opy_][0] == l1lll1111l_opy_.l1lll1l1l1_opy_)
                )
            )
            or (self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'abbreviation'
                and (l1lll1111l_opy_.l1l11l1l11_opy_ == self.l111l1l1_opy_(l1l1ll1lll_opy_)
                     or (l1l1ll1lll_opy_ in l1llll1l1_opy_ and l1llll1l1_opy_[l1l1ll1lll_opy_][1] == l1lll1111l_opy_.l1l11l1l11_opy_)
                )
            )
        )
    def l1ll1ll1l1_opy_(self, l1l111llll_opy_):
        l1lll111l1_opy_ = 0
        for element in self._1lll11lll_opy_.l1l11ll_opy_:
            if element.t == "part-list":
                l1l111lll1_opy_ = 0
                for l1lll1111l_opy_ in element.l1ll_opy_:
                    if self._1llll11ll_opy_(l1lll1111l_opy_, l1l111llll_opy_):
                        self._1lll11lll_opy_.l1l11ll_opy_[l1lll111l1_opy_].l1ll_opy_[l1l111lll1_opy_].l11l1l11l_opy_(
                            self.l111l1l1_opy_(l1l111llll_opy_[l1l111llll_opy_.index(b25) + 1:]))
                    l1l111lll1_opy_ += 1
            l1lll111l1_opy_ += 1
    def l11l1lll_opy_(self, l1l111llll_opy_):
        l1lll111l1_opy_ = 0
        for element in self._1lll11lll_opy_.l1l11ll_opy_:
            if element.t == "part-list":
                l1l111lll1_opy_ = 0
                for l1lll1111l_opy_ in element.l1ll_opy_:
                    if self._1llll11ll_opy_(l1lll1111l_opy_, l1l111llll_opy_):
                        self._1lll11lll_opy_.l1l11ll_opy_[l1lll111l1_opy_].l1ll_opy_[l1l111lll1_opy_].l1l1l1ll_opy_(
                            self.l111l1l1_opy_(l1l111llll_opy_[l1l111llll_opy_.index(b25) + 1:]))
                    l1l111lll1_opy_ += 1
            l1lll111l1_opy_ += 1
    def l1l111ll_opy_(self, l1l111llll_opy_):
        l1lll111l1_opy_ = 0
        for element in self._1lll11lll_opy_.l1l11ll_opy_:
            if element.t == "part-list":
                l1l111lll1_opy_ = 0
                for l1lll1111l_opy_ in element.l1ll_opy_:
                    if self._1llll11ll_opy_(l1lll1111l_opy_, l1l111llll_opy_):
                        self._1lll11lll_opy_.l1l11ll_opy_[l1lll111l1_opy_].l1ll_opy_[l1l111lll1_opy_].l1ll1ll11l_opy_(
                            self.l111l1l1_opy_(l1l111llll_opy_[l1l111llll_opy_.index(b25) + 1:]))
                    l1l111lll1_opy_ += 1
            l1lll111l1_opy_ += 1
    def l1ll1lll11_opy_ (self):
        l11lllll1_opy_ = 0
        for key in  self.l1ll1l1l11_opy_.items():
            l111l_opy_ = l1l1l1llll_opy_()
            l1111lll_opy_ = l1l1l11l1l_opy_()
            l1lll111l1_opy_ = 0
            for element in self._1lll11lll_opy_.l1l11ll_opy_:
                if element.t == "part" and ((self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'name' and element.l1lll1l1l1_opy_ == key[0]) or (self._1ll11ll11_opy_[self._1l_opy_]["parts"] == 'abbreviation' and element.l1l11l1l11_opy_ == key[0])):
                    if key[1][0] != "":
                        l1111lll_opy_.l1l1l1ll1l_opy_(key[1][0])
                    if key[1][1] != "":
                        l1111lll_opy_.l11ll1l1_opy_(key[1][1])
                    if key[1][2] != "":
                        l1111lll_opy_.l11lll11l_opy_(key[1][2])
                    if key[1][3]:
                        l1111lll_opy_.l1llllll1_opy_(key[1][3])
                        if key[1][4] != "":
                            l1111lll_opy_.l1l11l111_opy_(key[1][4])
                    l111l_opy_.l11l111_opy_(l1111lll_opy_)
                    element.l1lllll1_opy_[0].l11l1l_opy_.insert(0, l111l_opy_)
                l1lll111l1_opy_ += 1
            l11lllll1_opy_ += 1
    def l1ll1l1l_opy_(self, line, l1ll11l1ll_opy_):
        def l11l1ll1_opy_(a, b, c, d):
            if self._1l1lllll1_opy_ and not self._11111_opy_:
                for i in l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l1l_opy_:
                    if i.t == "note":
                        i.l1l111l1l_opy_(l1lll1l11l_opy_ = int(self._1llll1l1l_opy_) * self._1l1l1l111_opy_ * 4 / int(self._1l111l111_opy_))
            self._1l1l1l1l_opy_ += 1
            self._1ll1l1ll_opy_ [self._1ll111_opy_-1] = [self._1ll111_opy_, self._1l1l1l1l_opy_]
            l1l11ll1l1_opy_ = l1l1l11l_opy_()
            l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1ll1l11ll_opy_ (l1l11ll1l1_opy_)
            l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l111l1ll_opy_(self._1l1l1l1l_opy_ + 1)
            self._11111_opy_ = False
            self._1l1lllll1_opy_ = False
            self.l1ll1111ll_opy_ = 0
            self.l11l11l_opy_ = []
        def l11l11ll1_opy_(sign, line, l11l1ll_opy_, braille):
            l1l11l1l_opy_ = l111111l1_opy_()
            l1l11l1l_opy_.l1111111_opy_(sign)
            l1l11l1l_opy_.l1ll11_opy_(line)
            if l11l1ll_opy_ !="no":
                l1l11l1l_opy_.l1llll111_opy_(l11l1ll_opy_)
            if braille !="no":
                l1l11l1l_opy_.l11l1l1ll_opy_(braille)
            if self._1lllllll1_opy_:
                for event in l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l1l_opy_:
                    if event.t == "attributes":
                        event.l11l111_opy_(l1l11l1l_opy_)
            else:
                l111l_opy_ = l1l1l1llll_opy_()
                l111l_opy_.l11l111_opy_(l1l11l1l_opy_)
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l111l_opy_)
                self._1lllllll1_opy_ = True
        def l11l1_opy_(l1ll111l_opy_, a, b, c):
            key = l1l11lll_opy_()
            key.l1lll11_opy_(l1ll111l_opy_)
            if self._1lllllll1_opy_:
                for event in l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l1l_opy_:
                    if event.t == "attributes":
                        event.l11l111_opy_(key)
            else:
                l111l_opy_ = l1l1l1llll_opy_()
                l111l_opy_.l11l111_opy_(key)
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l111l_opy_)
                self._1lllllll1_opy_ = True
            self._111lll1_opy_ = int(l1ll111l_opy_)
        def l111llll_opy_(l1ll1l111_opy_, l111l1ll1_opy_, symbol, l1lll11ll_opy_):
            self._1llll1l1l_opy_ = l1ll1l111_opy_
            self._1l111l111_opy_ = l111l1ll1_opy_
            time = l11111111_opy_()
            time.l1l1l111_opy_(l1ll1l111_opy_)
            time.l1l11l1lll_opy_(l111l1ll1_opy_)
            time.l1lll1ll11_opy_(symbol)
            if self._1lllllll1_opy_:
                for event in l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l1l_opy_:
                    if event.t == "attributes":
                        event.l11l111_opy_(time)
            else:
                l111l_opy_ = l1l1l1llll_opy_()
                l111l_opy_.l11l111_opy_(time)
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l111l_opy_)
                self._1lllllll1_opy_ = True
        def l1ll1ll1l_opy_(type, value):
            l1l111l1ll_opy_ = l1l1ll1ll_opy_()
            if type != "no":
                l1l111l1ll_opy_.l111l1_opy_(type)
            l1l111l1ll_opy_.l1ll1111_opy_(self.l111l1l1_opy_(value))
            index = 0
            for element in l1ll11l1ll_opy_.l1l11ll_opy_:
                if element.t == "braille-global":
                    l1ll11l1ll_opy_.l1l11ll_opy_.insert(index, l1l111l1ll_opy_)
                    break
                if element.t == "part-list":
                    l1ll11l1ll_opy_.l1l11ll_opy_.insert(index, l1l111l1ll_opy_)
                    break
                index +=1
        def l11ll11ll_opy_(type, value):
            """work = Work()
            if type == "title":
                work.set_work_title(self.braille_to_text(value))
            elif type == "number":
                work.set_work_number(self.braille_to_text(value))"""
            if self._1lllll1ll_opy_:
                for event in l1ll11l1ll_opy_.l1l11ll_opy_:
                    if event.t == "work":
                        if type == "title":
                            event.l11l111l_opy_(self.l111l1l1_opy_(value))
                        elif type == "number":
                            event.l1l1ll11_opy_(self.l111l1l1_opy_(value))
            else:
                l1llll1l_opy_ = l111ll1_opy_()
                if type == "title":
                    l1llll1l_opy_.l11l111l_opy_(self.l111l1l1_opy_(value))
                elif type == "number":
                    l1llll1l_opy_.l1l1ll11_opy_(self.l111l1l1_opy_(value))
                index = 0
                for element in l1ll11l1ll_opy_.l1l11ll_opy_:
                    if element.t == "credit":
                        l1ll11l1ll_opy_.l1l11ll_opy_.insert(index, l1llll1l_opy_)
                        break
                    if element.t == "braille-global":
                        l1ll11l1ll_opy_.l1l11ll_opy_.insert(index, l1llll1l_opy_)
                        break
                    if element.t == "part-list":
                        l1ll11l1ll_opy_.l1l11ll_opy_.insert(index, l1llll1l_opy_)
                        break
                    index += 1
                self._1lllllll1_opy_ = True
        if line[-1:] == "\n":
            l1l111llll_opy_ = line[0:-1]
        else:
            l1l111llll_opy_ = line
        l1lllll_opy_ = {
            b123: (l11l1ll1_opy_, None, None, None, None),
            b126 + b13 + b3: (l11l1ll1_opy_, None, None, None, None),
            b345 + b34 + b123: (l11l11ll1_opy_, "G", "2", "no", "no"),
            b345 + b34 + b13: (l11l11ll1_opy_, "G", "2", "no", "hand"),
            b345 + b3456 + b123: (l11l11ll1_opy_, "F", "4", "no", "no"),
            b345 + b3456 + b13: (l11l11ll1_opy_, "F", "4", "no", "hand"),
            b345 + b346 + b123: (l11l11ll1_opy_, "C", "4", "no", "no"),
            b345 + b34 + b4 + b123: (l11l11ll1_opy_, "G", "1", "no", "no"),
            b345 + b34 + b4 + b13: (l11l11ll1_opy_, "G", "1", "no", "hand"),
            b345 + b34 + b45 + b123: (l11l11ll1_opy_, "G", "2", "no", "double"),
            b345 + b34 + b45 + b13: (l11l11ll1_opy_, "G", "2", "no", "double-hand"),
            b345 + b34 + b456 + b123: (l11l11ll1_opy_, "G", "3", "no", "no"),
            b345 + b34 + b456 + b13: (l11l11ll1_opy_, "G", "3", "no", "hand"),
            b345 + b34 + b5 + b123: (l11l11ll1_opy_, "G", "4", "no", "no"),
            b345 + b34 + b5 + b13: (l11l11ll1_opy_, "G", "4", "no", "hand"),
            b345 + b34 + b46 + b123: (l11l11ll1_opy_, "G", "5", "no", "no"),
            b345 + b34 + b46 + b13: (l11l11ll1_opy_, "G", "5", "no", "hand"),
            b345 + b3456 + b4 + b123: (l11l11ll1_opy_, "F", "1", "no", "no"),
            b345 + b3456 + b4 + b13: (l11l11ll1_opy_, "F", "1", "no", "hand"),
            b345 + b3456 + b45 + b123: (l11l11ll1_opy_, "F", "2", "no", "no"),
            b345 + b3456 + b45 + b13: (l11l11ll1_opy_, "F", "2", "no", "hand"),
            b345 + b3456 + b456 + b123: (l11l11ll1_opy_, "F", "3", "no", "no"),
            b345 + b3456 + b456 + b13: (l11l11ll1_opy_, "F", "3", "no", "hand"),
            b345 + b3456 + b5 + b123: (l11l11ll1_opy_, "F", "4", "no", "double"),
            b345 + b3456 + b5 + b13: (l11l11ll1_opy_, "F", "4", "no", "double-hand"),
            b345 + b3456 + b46 + b123: (l11l11ll1_opy_, "F", "5", "no", "no"),
            b345 + b3456 + b46 + b13: (l11l11ll1_opy_, "F", "5", "no", "hand"),
            b345 + b346 + b4 + b123: (l11l11ll1_opy_, "C", "1", "no", "no"),
            b345 + b346 + b45 + b123: (l11l11ll1_opy_, "C", "2", "no", "no"),
            b345 + b346 + b456 + b123: (l11l11ll1_opy_, "C", "3", "no", "no"),
            b345 + b346 + b5 + b123: (l11l11ll1_opy_, "C", "4", "no", "double"),
            b345 + b346 + b46 + b123: (l11l11ll1_opy_, "C", "5", "no", "no"),
            b345 + b34 + b123 + b3456 + b125: (l11l11ll1_opy_, "G", "2", "1", "no"),
            b345 + b34 + b13 + b3456 + b125: (l11l11ll1_opy_, "G", "2", "1", "hand"),
            b345 + b3456 + b123 + b3456 + b125: (l11l11ll1_opy_, "F", "4", "1", "no"),
            b345 + b3456 + b13 + b3456 + b125: (l11l11ll1_opy_, "F", "4", "1", "hand"),
            b345 + b346 + b123 + b3456 + b125: (l11l11ll1_opy_, "C", "4", "1", "no"),
            b345 + b34 + b4 + b123 + b3456 + b125: (l11l11ll1_opy_, "G", "1", "1", "no"),
            b345 + b34 + b4 + b13 + b3456 + b125: (l11l11ll1_opy_, "G", "1", "1", "hand"),
            b345 + b34 + b45 + b123 + b3456 + b125: (l11l11ll1_opy_, "G", "2", "1", "no"),
            b345 + b34 + b45 + b13 + b3456 + b125: (l11l11ll1_opy_, "G", "2", "1", "hand"),
            b345 + b34 + b456 + b123 + b3456 + b125: (l11l11ll1_opy_, "G", "3", "1", "no"),
            b345 + b34 + b456 + b13 + b3456 + b125: (l11l11ll1_opy_, "G", "3", "1", "hand"),
            b345 + b34 + b5 + b123 + b3456 + b125: (l11l11ll1_opy_, "G", "4", "1", "no"),
            b345 + b34 + b5 + b13 + b3456 + b125: (l11l11ll1_opy_, "G", "4", "1", "hand"),
            b345 + b34 + b46 + b123 + b3456 + b125: (l11l11ll1_opy_, "G", "5", "1", "no"),
            b345 + b34 + b46 + b13 + b3456 + b125: (l11l11ll1_opy_, "G", "5", "1", "hand"),
            b345 + b3456 + b4 + b123 + b3456 + b125: (l11l11ll1_opy_, "F", "1", "1", "no"),
            b345 + b3456 + b4 + b13 + b3456 + b125: (l11l11ll1_opy_, "F", "1", "1", "hand"),
            b345 + b3456 + b45 + b123 + b3456 + b125: (l11l11ll1_opy_, "F", "2", "1", "no"),
            b345 + b3456 + b45 + b13 + b3456 + b125: (l11l11ll1_opy_, "F", "2", "1", "hand"),
            b345 + b3456 + b456 + b123 + b3456 + b125: (l11l11ll1_opy_, "F", "3", "1", "no"),
            b345 + b3456 + b456 + b13 + b3456 + b125: (l11l11ll1_opy_, "F", "3", "1", "hand"),
            b345 + b3456 + b5 + b123 + b3456 + b125: (l11l11ll1_opy_, "F", "4", "1", "no"),
            b345 + b3456 + b5 + b13 + b3456 + b125: (l11l11ll1_opy_, "F", "4", "1", "hand"),
            b345 + b3456 + b46 + b123 + b3456 + b125: (l11l11ll1_opy_, "F", "5", "1", "no"),
            b345 + b3456 + b46 + b13 + b3456 + b125: (l11l11ll1_opy_, "F", "5", "1", "hand"),
            b345 + b346 + b4 + b123 + b3456 + b125: (l11l11ll1_opy_, "C", "1", "1", "no"),
            b345 + b346 + b45 + b123 + b3456 + b125: (l11l11ll1_opy_, "C", "2", "1", "no"),
            b345 + b346 + b456 + b123 + b3456 + b125: (l11l11ll1_opy_, "C", "3", "1", "no"),
            b345 + b346 + b5 + b123 + b3456 + b125: (l11l11ll1_opy_, "C", "4", "1", "no"),
            b345 + b346 + b46 + b123 + b3456 + b125: (l11l11ll1_opy_, "C", "5", "1", "no"),
            b345 + b34 + b123 + b3456 + b236: (l11l11ll1_opy_, "G", "2", "-1", "no"),
            b345 + b34 + b13 + b3456 + b236: (l11l11ll1_opy_, "G", "2", "-1", "hand"),
            b345 + b3456 + b123 + b3456 + b236: (l11l11ll1_opy_, "F", "4", "-1", "no"),
            b345 + b3456 + b13 + b3456 + b236: (l11l11ll1_opy_, "F", "4", "-1", "hand"),
            b345 + b346 + b123 + b3456 + b236: (l11l11ll1_opy_, "C", "4", "-1", "no"),
            b345 + b34 + b4 + b123 + b3456 + b236: (l11l11ll1_opy_, "G", "1", "-1", "no"),
            b345 + b34 + b4 + b13 + b3456 + b236: (l11l11ll1_opy_, "G", "1", "-1", "hand"),
            b345 + b34 + b45 + b123 + b3456 + b236: (l11l11ll1_opy_, "G", "2", "-1", "no"),
            b345 + b34 + b45 + b13 + b3456 + b236: (l11l11ll1_opy_, "G", "2", "-1", "hand"),
            b345 + b34 + b456 + b123 + b3456 + b236: (l11l11ll1_opy_, "G", "3", "-1", "no"),
            b345 + b34 + b456 + b13 + b3456 + b236: (l11l11ll1_opy_, "G", "3", "-1", "hand"),
            b345 + b34 + b5 + b123 + b3456 + b236: (l11l11ll1_opy_, "G", "4", "-1", "no"),
            b345 + b34 + b5 + b13 + b3456 + b236: (l11l11ll1_opy_, "G", "4", "-1", "hand"),
            b345 + b34 + b46 + b123 + b3456 + b236: (l11l11ll1_opy_, "G", "5", "-1", "no"),
            b345 + b34 + b46 + b13 + b3456 + b236: (l11l11ll1_opy_, "G", "5", "-1", "hand"),
            b345 + b3456 + b4 + b123 + b3456 + b236: (l11l11ll1_opy_, "F", "1", "-1", "no"),
            b345 + b3456 + b4 + b13 + b3456 + b236: (l11l11ll1_opy_, "F", "1", "-1", "hand"),
            b345 + b3456 + b45 + b123 + b3456 + b236: (l11l11ll1_opy_, "F", "2", "-1", "no"),
            b345 + b3456 + b45 + b13 + b3456 + b236: (l11l11ll1_opy_, "F", "2", "-1", "hand"),
            b345 + b3456 + b456 + b123 + b3456 + b236: (l11l11ll1_opy_, "F", "3", "-1", "no"),
            b345 + b3456 + b456 + b13 + b3456 + b236: (l11l11ll1_opy_, "F", "3", "-1", "hand"),
            b345 + b3456 + b5 + b123 + b3456 + b236: (l11l11ll1_opy_, "F", "4", "-1", "no"),
            b345 + b3456 + b5 + b13 + b3456 + b236: (l11l11ll1_opy_, "F", "4", "-1", "hand"),
            b345 + b3456 + b46 + b123 + b3456 + b236: (l11l11ll1_opy_, "F", "5", "-1", "no"),
            b345 + b3456 + b46 + b13 + b3456 + b236: (l11l11ll1_opy_, "F", "5", "-1", "hand"),
            b345 + b346 + b4 + b123 + b3456 + b236: (l11l11ll1_opy_, "C", "1", "-1", "no"),
            b345 + b346 + b45 + b123 + b3456 + b236: (l11l11ll1_opy_, "C", "2", "-1", "no"),
            b345 + b346 + b456 + b123 + b3456 + b236: (l11l11ll1_opy_, "C", "3", "-1", "no"),
            b345 + b346 + b5 + b123 + b3456 + b236: (l11l11ll1_opy_, "C", "4", "-1", "no"),
            b345 + b346 + b46 + b123 + b3456 + b236: (l11l11ll1_opy_, "C", "5", "-1", "no"),
            b16: (l11l1_opy_, "0", None, None, None),
            b146: (l11l1_opy_, "1", None, None, None),
            b146 + b146: (l11l1_opy_, "2", None, None, None),
            b146 + b146 + b146: (l11l1_opy_, "3", None, None, None),
            b3456 + b145 + b146: (l11l1_opy_, "4", None, None, None),
            b3456 + b15 + b146: (l11l1_opy_, "5", None, None, None),
            b3456 + b124 + b146: (l11l1_opy_, "6", None, None, None),
            b3456 + b1245 + b146: (l11l1_opy_, "7", None, None, None),
            b126: (l11l1_opy_, "-1", None, None, None),
            b126 + b126: (l11l1_opy_, "-2", None, None, None),
            b126 + b126 + b126: (l11l1_opy_, "-3", None, None, None),
            b3456 + b145 + b126: (l11l1_opy_, "-4", None, None, None),
            b3456 + b15 + b126: (l11l1_opy_, "-5", None, None, None),
            b3456 + b124 + b126: (l11l1_opy_, "-6", None, None, None),
            b3456 + b1245 + b126: (l11l1_opy_, "-7", None, None, None),
            b16 + b146: (l11l1_opy_, "1", None, None, None),
            b16 + b16 + b146: (l11l1_opy_, "1", None, None, None),
            b16 + b16 + b16 + b146: (l11l1_opy_, "1", None, None, None),
            b3456 + b145 + b16 + b146: (l11l1_opy_, "1", None, None, None),
            b3456 + b15 + b16 + b146: (l11l1_opy_, "1", None, None, None),
            b3456 + b124 + b16 + b146: (l11l1_opy_, "1", None, None, None),
            b16 + b126: (l11l1_opy_, "-1", None, None, None),
            b16 + b16 + b126: (l11l1_opy_, "-1", None, None, None),
            b16 + b16 + b16 + b126: (l11l1_opy_, "-1", None, None, None),
            b3456 + b145 + b16 + b126: (l11l1_opy_, "-1", None, None, None),
            b3456 + b15 + b16 + b126: (l11l1_opy_, "-1", None, None, None),
            b3456 + b124 + b16 + b126: (l11l1_opy_, "-1", None, None, None),
            b16 + b146 + b146: (l11l1_opy_, "2", None, None, None),
            b16 + b16 + b146 + b146: (l11l1_opy_, "2", None, None, None),
            b16 + b16 + b16 + b146 + b146: (l11l1_opy_, "2", None, None, None),
            b3456 + b145 + b16 + b146 + b146: (l11l1_opy_, "2", None, None, None),
            b3456 + b15 + b16 + b146 + b146: (l11l1_opy_, "2", None, None, None),
            b16 + b126 + b126: (l11l1_opy_, "-2", None, None, None),
            b16 + b16 + b126 + b126: (l11l1_opy_, "-2", None, None, None),
            b16 + b16 + b16 + b126 + b126: (l11l1_opy_, "-2", None, None, None),
            b3456 + b145 + b16 + b126 + b126: (l11l1_opy_, "-2", None, None, None),
            b3456 + b15 + b16 + b126 + b126: (l11l1_opy_, "-2", None, None, None),
            b16 + b146 + b146 + b146: (l11l1_opy_, "3", None, None, None),
            b16 + b16 + b146 + b146 + b146: (l11l1_opy_, "3", None, None, None),
            b16 + b16 + b16 + b146 + b146 + b146: (l11l1_opy_, "3", None, None, None),
            b3456 + b145 + b16 + b146 + b146 + b146: (l11l1_opy_, "3", None, None, None),
            b16 + b126 + b126 + b126: (l11l1_opy_, "-3", None, None, None),
            b16 + b16 + b126 + b126 + b126: (l11l1_opy_, "-3", None, None, None),
            b16 + b16 + b16 + b126 + b126 + b126: (l11l1_opy_, "-3", None, None, None),
            b3456 + b145 + b16 + b126 + b126 + b126: (l11l1_opy_, "-3", None, None, None),
            b16 + b3456 + b145 + b146: (l11l1_opy_, "4", None, None, None),
            b16 + b16 + b3456 + b145 + b146: (l11l1_opy_, "4", None, None, None),
            b16 + b16 + b16 + b3456 + b145 + b146: (l11l1_opy_, "4", None, None, None),
            b16 + b3456 + b145 + b126: (l11l1_opy_, "-4", None, None, None),
            b16 + b16 + b3456 + b145 + b126: (l11l1_opy_, "-4", None, None, None),
            b16 + b16 + b16 + b3456 + b145 + b126: (l11l1_opy_, "-4", None, None, None),
            b16 + b3456 + b15 + b146: (l11l1_opy_, "5", None, None, None),
            b16 + b16 + b3456 + b15 + b146: (l11l1_opy_, "5", None, None, None),
            b16 + b3456 + b15 + b126: (l11l1_opy_, "-5", None, None, None),
            b16 + b16 + b3456 + b15 + b126: (l11l1_opy_, "-5", None, None, None),
            b16 + b3456 + b124 + b146: (l11l1_opy_, "6", None, None, None),
            b16 + b3456 + b124 + b126: (l11l1_opy_, "-6", None, None, None),
            b46 + b14: (l111llll_opy_, "4", "4", "common", None),
            b456 + b14: (l111llll_opy_, "2", "2", "cut", None)
        }
        (l1111l11_opy_, sign, line, l11l1ll_opy_, braille) = l1lllll_opy_.get(l1l111llll_opy_, (None, None, None, None, None))
        if l1111l11_opy_:
            l1111l11_opy_(sign, line, l11l1ll_opy_, braille)
        if l1l111llll_opy_[0] == NumeralPrefix:
            l1lll11l_opy_ = l11l1llll_opy_ = ""
            for char in l1l111llll_opy_[1:]:
                if char in braille_high_numeral_dict:
                    l1lll11l_opy_ += braille_high_to_numeral(char)
                if char in braille_low_numeral_dict:
                    l11l1llll_opy_ += braille_low_to_numeral(char)
            if l11l1llll_opy_ != "":
                l111llll_opy_(l1lll11l_opy_, l11l1llll_opy_, "no", "no")
        if b2356 + b3456 in l1l111llll_opy_:
            if l1l111llll_opy_[0] == b13456 or l1l111llll_opy_[0:2] == b13456 + b3:
                l1l1lll1ll_opy_ = "whole"
            elif l1l111llll_opy_[0] == b1345 or l1l111llll_opy_[0:2] == b1345 + b3:
                l1l1lll1ll_opy_ = "half"
            elif l1l111llll_opy_[0] == b1456 or l1l111llll_opy_[0:2] == b1456 + b3:
                l1l1lll1ll_opy_ = "quarter"
            elif l1l111llll_opy_[0] == b145 or l1l111llll_opy_[0:2] == b145 + b3:
                l1l1lll1ll_opy_ = "eighth"
            l1lll11l11_opy_ = l1l111llll_opy_.index(b3456)
            l111l1l11_opy_ = l1l111llll_opy_[l1lll11l11_opy_+1:]
            l1l1l11l1_opy_ = ""
            for char in l111l1l11_opy_:
                l1l1l11l1_opy_ += braille_high_to_numeral(char)
            l1l11_opy_ = l1l11l1_opy_()
            l1l1ll1ll1_opy_ = l1ll111lll_opy_()
            l1l1ll1ll1_opy_.l1llll1ll_opy_(l1l1lll1ll_opy_)
            if l1l111llll_opy_[1] == b3:
                l1l1ll1ll1_opy_.l11l1l1l1_opy_(True)
            l1l1ll1ll1_opy_.l111l11l_opy_(l1l1l11l1_opy_)
            l1l11_opy_.l11l111_opy_(l1l1ll1ll1_opy_)
            l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l1l11_opy_)
        if b2356 + b6 + b3456 in l1l111llll_opy_:
            l11lll1l_opy_ = l1l111llll_opy_.index(b3456)
            l111l1l11_opy_ = l1l111llll_opy_[l11lll1l_opy_+1:]
            l1l1l11l1_opy_ = ""
            for char in l111l1l11_opy_:
                l1l1l11l1_opy_ += braille_high_to_numeral(char)
            #l1l11_opy_ = l1l11l1_opy_()
            l1ll11l1l1_opy_ = l11llll1l_opy_()
            l1ll11l1l1_opy_.l1l11l1l1l_opy_(True)
            l1ll11l1l1_opy_.l1l1111l1_opy_(l1l1l11l1_opy_)
            #l1l11_opy_.l11l111_opy_(l1ll11l1l1_opy_)
            l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l1ll11l1l1_opy_)
        if l1l111llll_opy_[0:6] == "".join([b56, b23, b23, b14, b2345, b25]):
            l1ll1ll1l_opy_("title", l1l111llll_opy_[6:])
        elif l1l111llll_opy_[0:6] == "".join([b56, b23, b23, b14, b234, b25]):
            l1ll1ll1l_opy_("subtitle", l1l111llll_opy_[6:])
        elif l1l111llll_opy_[0:6] == "".join([b56, b23, b23, b14, b14, b25]):
            l1ll1ll1l_opy_("composer", l1l111llll_opy_[6:])
        elif l1l111llll_opy_[0:6] == "".join([b56, b23, b23, b14, b123, b25]):
            l1ll1ll1l_opy_("lyricist", l1l111llll_opy_[6:])
        elif l1l111llll_opy_[0:6] == "".join([b56, b23, b23, b14, b1, b25]):
            l1ll1ll1l_opy_("arranger", l1l111llll_opy_[6:])
        elif l1l111llll_opy_[0:6] == "".join([b56, b23, b23, b14, b1235, b25]):
            l1ll1ll1l_opy_("rights", l1l111llll_opy_[6:])
        elif l1l111llll_opy_[0:6] == "".join([b56, b23, b23, b14, b2456, b25]):
            l1ll1ll1l_opy_("no", l1l111llll_opy_[6:])
        if l1l111llll_opy_[0:6] == "".join([b56, b23, b23, b2456, b2345, b25]):
            l11ll11ll_opy_("title", l1l111llll_opy_[6:])
        elif l1l111llll_opy_[0:6] == "".join([b56, b23, b23, b2456, b1345, b25]):
            l11ll11ll_opy_("number", l1l111llll_opy_[6:])
        if l1l111llll_opy_[0:2] == b345 + b345 and l1l111llll_opy_[-1] == b3:
            l1l11_opy_ = l1l11l1_opy_()
            words = l11l1111_opy_()
            words.l1l1l11l11_opy_(self.l111l1l1_opy_(l1l111llll_opy_[2:-1]).strip())
            words.l1111_opy_(self._1ll111_opy_)
            l1l11_opy_.l11l111_opy_(words)
            l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l1l11_opy_)
        if l1l111llll_opy_[0] == b56 and l1l111llll_opy_[1] == b23 and l1l111llll_opy_[2] not in [b23, b3]:
            self.note.l1lll11111_opy_("single")
            self.note.l1111llll_opy_(self.l111l1l1_opy_(l1l111llll_opy_[2:]))
        if l1l111llll_opy_[0:4] == b56 + b23 + b23 + b13:
            l1llll11l1_opy_ = l1ll111111_opy_()
            l1llll11l1_opy_.l1ll11lll_opy_(self.l111l1l1_opy_(l1l111llll_opy_[4:]).strip())
            l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l1llll11l1_opy_)
        if l1l111llll_opy_ in self._1l111l11_opy_:
            self.l1lll111_opy_(l1l111llll_opy_)
        if l1l111llll_opy_[:5] == "".join([b56, b23, b3, b134, b1234]):
            self.l1ll1ll1l1_opy_(l1l111llll_opy_)
        if l1l111llll_opy_[:5] == "".join([b56, b23, b3, b134, b14]):
            self.l11l1lll_opy_(l1l111llll_opy_)
        if l1l111llll_opy_[:5] == "".join([b56, b23, b3, b134, b1236]):
            self.l1l111ll_opy_(l1l111llll_opy_)
        if l1l111llll_opy_[:7] == "".join([b56, b23, b3, b2345, b1235, b145, b24]):
            if self.l111l1l1_opy_(l1l111llll_opy_[8:l1l111llll_opy_.index(b25)]) in self.l1ll1l1l11_opy_:
                self.l1ll1l1l11_opy_[self.l111l1l1_opy_(l1l111llll_opy_[8:l1l111llll_opy_.index(b25)])][0] = l111l1l1_opy_(l1l111llll_opy_[l1l111llll_opy_.index(b25) + 1:])
            else:
                self.l1ll1l1l11_opy_[self.l111l1l1_opy_(l1l111llll_opy_[8:l1l111llll_opy_.index(b25)])] = [self.l111l1l1_opy_(l1l111llll_opy_[l1l111llll_opy_.index(b25) + 1:]), "", "", False, ""]
        if l1l111llll_opy_[:7] == "".join([b56, b23, b3, b2345, b1235, b14, b125]):
            if self.l111l1l1_opy_(l1l111llll_opy_[8:l1l111llll_opy_.index(b25)]) in self.l1ll1l1l11_opy_:
                self.l1ll1l1l11_opy_[self.l111l1l1_opy_(l1l111llll_opy_[8:l1l111llll_opy_.index(b25)])][1] = self.l111l1l1_opy_(l1l111llll_opy_[l1l111llll_opy_.index(b25) + 1:])
            else:
                self.l1ll1l1l11_opy_[self.l111l1l1_opy_(l1l111llll_opy_[8:l1l111llll_opy_.index(b25)])] = ["", self.l111l1l1_opy_(l1l111llll_opy_[l1l111llll_opy_.index(b25) + 1:]), "", False, ""]
        if l1l111llll_opy_[:7] == "".join([b56, b23, b3, b2345, b1235, b135, b14]):
            if self.l111l1l1_opy_(l1l111llll_opy_[8:l1l111llll_opy_.index(b25)]) in self.l1ll1l1l11_opy_:
                self.l1ll1l1l11_opy_[self.l111l1l1_opy_(l1l111llll_opy_[8:l1l111llll_opy_.index(b25)])][2] = self.l111l1l1_opy_(l1l111llll_opy_[l1l111llll_opy_.index(b25) + 1:])
            else:
                self.l1ll1l1l11_opy_[self.l111l1l1_opy_(l1l111llll_opy_[8:l1l111llll_opy_.index(b25)])] = ["", "", self.l111l1l1_opy_(l1l111llll_opy_[l1l111llll_opy_.index(b25) + 1:]), False, ""]
        if l1l111llll_opy_[:7] == "".join([b56, b23, b3, b2345, b1235, b145, b135]):
            if self.l111l1l1_opy_(l1l111llll_opy_[8:l1l111llll_opy_.index(b25)]) in self.l1ll1l1l11_opy_:
                self.l1ll1l1l11_opy_[self.l111l1l1_opy_(l1l111llll_opy_[8:l1l111llll_opy_.index(b25)])][3] = True
                self.l1ll1l1l11_opy_[self.l111l1l1_opy_(l1l111llll_opy_[8:l1l111llll_opy_.index(b25)])][4] = self.l111l1l1_opy_(l1l111llll_opy_[l1l111llll_opy_.index(b25) + 1:])
            else:
                self.l1ll1l1l11_opy_[self.l111l1l1_opy_(l1l111llll_opy_[8:l1l111llll_opy_.index(b25)])] = ["", "", "", True, self.l111l1l1_opy_(l1l111llll_opy_[l1l111llll_opy_.index(b25) + 1:])]
        if l1l111llll_opy_ == "".join([b46, b46, b345]):
            self._1lll1lll_opy_ = False
            l1lll111l1_opy_ = 0
            for element in self._1lll11lll_opy_.l1l11ll_opy_:
                if element.t == "part-list":
                    self._1lll11lll_opy_.l1l11ll_opy_[l1lll111l1_opy_].l1ll_opy_[self._1ll111_opy_ - 1].l11l1ll11_opy_("-1")
                l1lll111l1_opy_ += 1
        if l1l111llll_opy_ == "".join([b456, b456, b345]):
            self._1lll1lll_opy_ = True
            l1lll111l1_opy_ = 0
            for element in self._1lll11lll_opy_.l1l11ll_opy_:
                if element.t == "part-list":
                    self._1lll11lll_opy_.l1l11ll_opy_[l1lll111l1_opy_].l1ll_opy_[self._1ll111_opy_ - 1].l11l1ll11_opy_("1")
                l1lll111l1_opy_ += 1
        if l1l111llll_opy_[0] == NumeralPrefix and l1l111llll_opy_[-1] == b134:
            l1l11l1ll_opy_ = ""
            for char in l1l111llll_opy_[1:-1]:
                if char in braille_high_numeral_dict:
                    l1l11l1ll_opy_ += braille_high_to_numeral(char)
            l11llllll_opy_ = int(l1l11l1ll_opy_)
            l111l11_opy_ = l11llll_opy_()
            l111l11_opy_.l1l11l11_opy_(str(l11llllll_opy_))
            if self._1lllllll1_opy_:
                for event in l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l1l_opy_:
                    if event.t == "attributes":
                        event.l11l111_opy_(l111l11_opy_)
            else:
                l111l_opy_ = l1l1l1llll_opy_()
                l111l_opy_.l11l111_opy_(l111l11_opy_)
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l111l_opy_)
                self._1lllllll1_opy_ = True
            #l1ll11l1ll_opy_.l1l11ll_opy_[-(1 + self._parts - self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l111l11_opy_)
            note = l111ll1l1_opy_()
            note.rest = True
            l1lll1l11l_opy_ = int(self._1llll1l1l_opy_) * self._1l1l1l111_opy_ * 4 / int(self._1l111l111_opy_)
            note.l1l111l1l_opy_(l1lll1l11l_opy_)
            note.l1ll1l11l_opy_("1")
            note.l11lllll_opy_("100")
            l1ll11l1ll_opy_.l1l11ll_opy_[-(1 + self._parts - self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(note)
            if l11llllll_opy_ > 1:
                for l1l11ll1l1_opy_ in range(l11llllll_opy_ - 1):
                    l11l1ll1_opy_(None, None, None, None)
                    note = l111ll1l1_opy_()
                    note.rest = True
                    l1lll1l11l_opy_ = int(self._1llll1l1l_opy_) * self._1l1l1l111_opy_ * 4 / int(self._1l111l111_opy_)
                    note.l1l111l1l_opy_(l1lll1l11l_opy_)
                    note.l1ll1l11l_opy_("1")
                    note.l11lllll_opy_("100")
                    l1ll11l1ll_opy_.l1l11ll_opy_[-(1 + self._parts - self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(note)
    def l11l1111l_opy_(self, line, l1ll11l1ll_opy_):
        def l1ll1llll_opy_():
            if self._1l1lllll1_opy_ and not self._11111_opy_:
                for i in l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l1l_opy_:
                    if i.t == "note":
                        i.l1l111l1l_opy_(l1lll1l11l_opy_ = int(self._1llll1l1l_opy_) * self._1l1l1l111_opy_ * 4 / int(self._1l111l111_opy_))
            l1l1l11ll_opy_ = l1111lll1_opy_()
            l1l1l11ll_opy_.l1lll1lll1_opy_("right")
            l1l1l11ll_opy_.l1111l1ll_opy_("light-light")
            l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l1l1l11ll_opy_)
            self._1l1l1l1l_opy_ += 1
            self._1ll1l1ll_opy_ [self._1ll111_opy_-1] = [self._1ll111_opy_, self._1l1l1l1l_opy_]
            l1l11ll1l1_opy_ = l1l1l11l_opy_()
            l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1ll1l11ll_opy_(l1l11ll1l1_opy_)
            l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l111l1ll_opy_(self._1l1l1l1l_opy_ + 1)
            l1l11ll111_opy_ = l1llllllll_opy_()
            l1l11ll111_opy_.l1l111l11l_opy_("yes")
            l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l1l11ll111_opy_)
            self._11111_opy_ = False
            self._1l1lllll1_opy_ = False
        if b126 + b345 in line:
            l1l111llll_opy_ = line.replace(b126 + b345, l1l1lll_opy_[b126 + b345])
            line = l1l111llll_opy_
        while b345 + b345 in line:
            l1ll11111l_opy_ = line.index(b345 + b345)
            try:
                l11111l1l_opy_ = line.index(b3)
            except:
                l11111l1l_opy_ = len(line)
            words = line[l1ll11111l_opy_+2:l11111l1l_opy_]
            l1l111llll_opy_ = line.replace(line[l1ll11111l_opy_:l11111l1l_opy_ + 1], "_words_" + self.l111l1l1_opy_(line[l1ll11111l_opy_ + 2:l11111l1l_opy_]) + "·")
            line = l1l111llll_opy_
        for element in l1l1lll_opy_:
            if element in line:
                l1l111llll_opy_ = line.replace(element, l1l1lll_opy_[element])
                line = l1l111llll_opy_
        l11ll1lll_opy_ = line.split("·")
        self._1lllllll1_opy_ = False
        l1l1ll_opy_ = False # note of the l111ll11l_opy_
        l11111l11_opy_ = False # l1l1ll111_opy_ l11lll11_opy_ l1lllll1l_opy_ or l111111l_opy_
        l1ll11ll1l_opy_ = False # braille l1l1ll1l1l_opy_ sign
        l11lll1l1_opy_ = False # note or interval braille sign
        l1l1l11111_opy_ = False # braille l11ll1ll1_opy_ sign
        l11ll11_opy_ = False # b26 l1l1l111ll_opy_ l1111ll1l_opy_ l1lll1l11l_opy_
        l1l11lllll_opy_ = False # b5 + b26 l1l1l111ll_opy_ l1111ll1l_opy_ l1lll1l11l_opy_
        l1ll111l1_opy_ = False
        l1l111ll1l_opy_ = False
        l1llll1111_opy_ = False
        l1ll1ll_opy_ = False
        l111111_opy_ = False
        l1111ll1_opy_ = False
        l1111111l_opy_ = False
        l1l11lll1l_opy_ = False
        l1l1l11lll_opy_ = False
        l111l1111_opy_ = False
        l1l1l111l_opy_ = False
        l11ll1_opy_ = False
        l1ll1111l_opy_ = False
        l1lll11l1l_opy_ = False
        l1l1l1lll1_opy_ = 1 # used for braille l1l1ll11l1_opy_ or part l1l11ll1l1_opy_ in-l1ll1l1111_opy_, l1l11ll1ll_opy_ to l1l1l1lll1_opy_ in l1l1ll1_opy_ and in the l111ll11l_opy_
        l1ll1l11l1_opy_ = False
        l1l1l11ll_opy_ = False
        for content in l11ll1lll_opy_:
            if content == "crescendo":
                l1l11_opy_ = l1l11l1_opy_()
                l1l1l1ll1_opy_ = l1l1llll1_opy_()
                l1l1l1ll1_opy_.l1llll11l_opy_(True)
                l1l1l1ll1_opy_.l11_opy_("crescendo")
                l1l11_opy_.l11l111_opy_(l1l1l1ll1_opy_)
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l1l11_opy_)
            if content == "diminuendo":
                l1l11_opy_ = l1l11l1_opy_()
                l1l1l1ll1_opy_ = l1l1llll1_opy_()
                l1l1l1ll1_opy_.l1llll11l_opy_(True)
                l1l1l1ll1_opy_.l11_opy_("diminuendo")
                l1l11_opy_.l11l111_opy_(l1l1l1ll1_opy_)
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l1l11_opy_)
            if content in ["end_crescendo", "end_diminuendo"]:
                l1l11_opy_ = l1l11l1_opy_()
                l1l1l1ll1_opy_ = l1l1llll1_opy_()
                l1l1l1ll1_opy_.l1llll11l_opy_(False)
                l1l1l1ll1_opy_.l11_opy_("stop")
                l1l11_opy_.l11l111_opy_(l1l1l1ll1_opy_)
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l1l11_opy_)
            if content[:7] == "_words_":
                l1l11_opy_ = l1l11l1_opy_()
                words = l11l1111_opy_()
                words.l1l1l11l11_opy_(content[7:])
                words.l1111_opy_(self._1ll111_opy_)
                l1l11_opy_.l11l111_opy_(words)
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l1l11_opy_)
            if content == "pedal_start":
                l1l11_opy_ = l1l11l1_opy_()
                l1ll111ll_opy_ = l11111l1_opy_()
                l1ll111ll_opy_.l1ll11lll1_opy_(True)
                l1ll111ll_opy_.l1ll1lllll_opy_("start")
                l1l11_opy_.l11l111_opy_(l1ll111ll_opy_)
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l1l11_opy_)
            if content == "pedal_stop":
                l1l11_opy_ = l1l11l1_opy_()
                l1ll111ll_opy_ = l11111l1_opy_()
                l1ll111ll_opy_.l1ll11lll1_opy_(True)
                l1ll111ll_opy_.l1ll1lllll_opy_("stop")
                l1l11_opy_.l11l111_opy_(l1ll111ll_opy_)
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l1l11_opy_)
            if content == "dot":
                self.note.dot = True
                l1lll1l11l_opy_ = l1lll1l11l_opy_ * 3 / 2
                self.note.l1l111l1l_opy_(l1lll1l11l_opy_)
            if content == "short_appoggiatura":
                l11ll11_opy_ = True
            if content == "appoggiatura":
                l1l11lllll_opy_ = True
            if content == "staccato":
                l1ll111l1_opy_ = True
            if content == "staccatissimo":
                l1l111ll1l_opy_ = True
            if content == "accent":
                l1llll1111_opy_ = True
            if content == "strong_accent":
                l1ll1ll_opy_ = True
            if content == "tenuto":
                l111111_opy_ = True
            if content == "trill":
                l1111ll1_opy_ = True
            if content == "inverted_mordent":
                l1111111l_opy_ = True
            if content == "inverted_mordent_long":
                l1l11lll1l_opy_ = True
            if content == "mordent":
                l1l1l11lll_opy_ = True
            if content == "mordent_long":
                l111l1111_opy_ = True
            if content == "arpeggiate":
                l1l1l111l_opy_ = True
            if content == "two_hands_arpeggiate":
                l11ll1_opy_ = True
            if content == "down_arpeggiate":
                l1ll1111l_opy_ = True
            if content == "down_two_hands_arpeggiate":
                l1lll11l1l_opy_ = True
            if content in ["triplet", "group3"]:
                self.l1ll1111ll_opy_ = 1
            if content == "start_phrasing_slur":
                self._1llll1lll_opy_ = "start"
            if l1l1ll_opy_ == False and content in l11l111l1_opy_:
                l1l1ll_opy_ = True
                self.note = l111ll1l1_opy_()
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(self.note)
            if l11lll1l1_opy_ and content in l11l111l1_opy_:
                self.note = l111ll1l1_opy_()
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(self.note)
                self.note.l11lllll_opy_(str(self._1l11l11ll_opy_))
                l11111l11_opy_ = False
                l1ll11ll1l_opy_ = False
                l11lll1l1_opy_ = False
                l1l1l11111_opy_ = False
            if content in l11ll1111_opy_:
                l11111l11_opy_ = True
                l111lll_opy_ = l11ll1111_opy_[content]
                self.note.l1l1111_opy_(l11ll1111_opy_[content])
                self.note.l11l11_opy_(content)
            if content in l1l1l1l11_opy_:
                l1ll11ll1l_opy_ = True
                l1ll11l_opy_ = int(l1l1l1l11_opy_[content])
            if content in l111lll1l_opy_:
                if content not in l111l1lll_opy_:
                    self._11111_opy_ = True
                l11lll1l1_opy_ = True
                self.note.l1l1llll11_opy_(l1ll1_opy_[content])
                self.note.set_type(l111lll1l_opy_[content])
                l1lll1l11l_opy_ = int(l1l111111_opy_[l111lll1l_opy_[content]] / 256 * self._1l1l1l111_opy_)
                if l1lll1l11l_opy_ > int(self._1llll1l1l_opy_) * self._1l1l1l111_opy_ and not self._11111_opy_:
                    l1lll1l11l_opy_ = int(self._1llll1l1l_opy_) * self._1l1l1l111_opy_
                if l11ll11_opy_ or l1l11lllll_opy_:
                    self.note.l1lllll111_opy_ = True
                    if l11ll11_opy_:
                        self.note.l1111l11l_opy_ = "yes"
                        l11ll11_opy_ = False
                    if l1l11lllll_opy_:
                        self.note.l1111l11l_opy_ = "no"
                        l1l11lllll_opy_ = False
                else:
                    if self.l1ll1111ll_opy_ != 0 or self.l11l1l1_opy_:
                        self.note.l1l111l1l_opy_(l1lll1l11l_opy_ * 2 / 3)
                    else:
                        self.note.l1l111l1l_opy_(l1lll1l11l_opy_)
                self.note.l1ll1l11l_opy_(str(l1l1l1lll1_opy_))
                if l11111l11_opy_:
                    self.l11l11l_opy_.append([l1ll1_opy_[content], l111lll_opy_])
                else:
                    self.note.l1l1111_opy_(l11l11lll_opy_[(l1ll1_opy_[content], self._111lll1_opy_)])
                if len(self.l11l11l_opy_)> 0:
                    for l1l1lll1l_opy_ in self.l11l11l_opy_:
                        if l1l1lll1l_opy_[0] == l1ll1_opy_[content]:
                            self.note.l1l1111_opy_(l1l1lll1l_opy_[1])
                if self._1l11lll11_opy_ == "":
                    self._1l11lll11_opy_ = l1ll1_opy_[content]
                if l1ll11ll1l_opy_ == False:
                    self._1l11l11ll_opy_ += l1l111lll_opy_[(self._1l11lll11_opy_, l1ll1_opy_[content])]
                    self.note.l11lllll_opy_(str(self._1l11l11ll_opy_))
                else:
                    self._1l11l11ll_opy_ = l1ll11l_opy_
                    self.note.l11lllll_opy_(str(self._1l11l11ll_opy_))
                if self.l1ll1111ll_opy_ != 0 and content not in l111l1lll_opy_:
                    self.note.l1l1lll1l1_opy_("3")
                    self.note.l1ll111ll1_opy_("2")
                    if not self.note.l1lllll111_opy_:
                        self.l1ll1111ll_opy_ +=1
                    if self.l1ll1111ll_opy_ > 3:
                        self.l1ll1111ll_opy_ = 0
                if self.l11l1l1_opy_:
                    self.note.l1l1lll1l1_opy_("3")
                    self.note.l1ll111ll1_opy_("2")
                if l1ll111l1_opy_:
                    self.note.l1ll11l1l_opy_(True)
                    l1ll111l1_opy_ = False
                if l1l111ll1l_opy_:
                    self.note.l11l1l111_opy_(True)
                    l1l111ll1l_opy_ = False
                if l1llll1111_opy_:
                    self.note.l1l11111l_opy_(True)
                    l1llll1111_opy_ = False
                if l1ll1ll_opy_:
                    self.note.l1l1lll11_opy_(True)
                    l1ll1ll_opy_ = False
                if l111111_opy_:
                    self.note.l1l111l_opy_(True)
                    l111111_opy_ = False
                if l1111ll1_opy_:
                    self.note.l11111ll1_opy_(True)
                    l1111ll1_opy_ = False
                if l1111111l_opy_:
                    self.note.l1l111l1_opy_(True)
                    self.note.l1lll1111_opy_("above")
                    self.note.l1ll11llll_opy_("no")
                    l1111111l_opy_ = False
                if l1l11lll1l_opy_:
                    self.note.l1l111l1_opy_(True)
                    self.note.l1lll1111_opy_("above")
                    self.note.l1ll11llll_opy_("yes")
                    l1l11lll1l_opy_ = False
                if l1l1l11lll_opy_:
                    self.note.l1l1ll1l1_opy_(True)
                    self.note.l1l1l1_opy_("above")
                    self.note.l111ll1l_opy_("no")
                    l1l1l11lll_opy_ = False
                if l111l1111_opy_:
                    self.note.l1l1ll1l1_opy_(True)
                    self.note.l1l1l1_opy_("above")
                    self.note.l111ll1l_opy_("yes")
                    l111l1111_opy_ = False
                if l1l1l111l_opy_:
                    self.note.l111ll_opy_(True)
                    l1l1l111l_opy_ = False
                if l11ll1_opy_:
                    self.note.l1llll1_opy_(True)
                    l11ll1_opy_ = False
                if l1ll1111l_opy_:
                    self.note.l111ll_opy_(True)
                    self.note.l1ll1lll1l_opy_("down")
                    l1ll1111l_opy_ = False
                if l1lll11l1l_opy_:
                    self.note.l1llll1_opy_(True)
                    self.note.l11l11111_opy_("down")
                    l1lll11l1l_opy_ = False
                if self._1llll1lll_opy_ == "continue":
                    if self._1l11l11l_opy_[2] == "1":
                        self.note.l1l11ll1l_opy_ = True
                        self.note.l1l1lll1_opy_ = "above"
                        self.note.l1111l111_opy_(self._1l11l11l_opy_[2])
                        self.note.l1l1111l_opy_ = "continue"
                    elif self._1l11l11l_opy_[2] == "2":
                        self.note.l1l1l1111l_opy_ = True
                        self.note.l11ll11l1_opy_ = "above"
                        self.note.l1ll11ll_opy_ = self._1l11l11l_opy_[2]
                        self.note.l1l1_opy_ = "continue"
                if self._1llll1lll_opy_ == "start":
                    self._1llll1lll_opy_ = "continue"
                    if "1" not in self._1l11l11l_opy_:
                        self._1l11l11l_opy_ [2] = "1"
                        self.note.l1l11ll1l_opy_ = True
                        self.note.l1l1lll1_opy_ = "above"
                        self.note.l1111l111_opy_(self._1l11l11l_opy_[2])
                        self.note.l1l1111l_opy_ = "start"
                    elif "2" not in self._1l11l11l_opy_:
                        self._1l11l11l_opy_ [2] = "2"
                        self.note.l1l1l1111l_opy_ = True
                        self.note.l11ll11l1_opy_ = "above"
                        self.note.l1ll11ll_opy_ = self._1l11l11l_opy_[2]
                        self.note.l1l1_opy_ = "start"
                if content not in l111l1lll_opy_:
                    self._1l11lll11_opy_ = l1ll1_opy_[content]
                self._111_opy_ = l111lll1l_opy_[content]
            if content in l111l1lll_opy_:
                if content == "rest123":
                    self._1l1lllll1_opy_ = True
                l11lll1l1_opy_ = True
                self.note.rest = True
                self.note.set_type(l111lll1l_opy_[content])
                l1lll1l11l_opy_ = l1l111111_opy_[l111lll1l_opy_[content]] / 256 * self._1l1l1l111_opy_
                if self.l1ll1111ll_opy_ != 0 or self.l11l1l1_opy_:
                    l1lll1l11l_opy_ = l1lll1l11l_opy_ * 2 / 3
                if l1lll1l11l_opy_ > int(self._1llll1l1l_opy_) * 4 * self._1l1l1l111_opy_ / int(self._1l111l111_opy_):
                    l1lll1l11l_opy_ = int(self._1llll1l1l_opy_) * self._1l1l1l111_opy_ * 4 / int(self._1l111l111_opy_)
                self.note.l1l111l1l_opy_(l1lll1l11l_opy_)
                self.note.l1ll1l11l_opy_(str(l1l1l1lll1_opy_))
                self.note.l11lllll_opy_("100")
                if self.l1ll1111ll_opy_ != 0:
                    self.note.l1l1lll1l1_opy_("3")
                    self.note.l1ll111ll1_opy_("2")
                    if not self.note.l1lllll111_opy_:
                        self.l1ll1111ll_opy_ +=1
                    if self.l1ll1111ll_opy_ > 3:
                        self.l1ll1111ll_opy_ = 0
                if self.l11l1l1_opy_:
                    self.note.l1l1lll1l1_opy_("3")
                    self.note.l1ll111ll1_opy_("2")
                if self._1llll1lll_opy_ == "continue":
                    if self._1l11l11l_opy_[2] == "1":
                        self.note.l1l11ll1l_opy_ = True
                        self.note.l1l1lll1_opy_ = "above"
                        self.note.l1111l111_opy_(self._1l11l11l_opy_[2])
                        self.note.l1l1111l_opy_ = "continue"
                    elif self._1l11l11l_opy_[2] == "2":
                        self.note.l1l1l1111l_opy_ = True
                        self.note.l11ll11l1_opy_ = "above"
                        self.note.l1ll11ll_opy_ = self._1l11l11l_opy_[2]
                        self.note.l1l1_opy_ = "continue"
                if self._1llll1lll_opy_ == "start":
                    self._1llll1lll_opy_ = "continue"
                    if "1" not in self._1l11l11l_opy_:
                        self._1l11l11l_opy_ [2] = "1"
                        self.note.l1l11ll1l_opy_ = True
                        self.note.l1l1lll1_opy_ = "above"
                        self.note.l1111l111_opy_(self._1l11l11l_opy_[2])
                        self.note.l1l1111l_opy_ = "start"
                    elif "2" not in self._1l11l11l_opy_:
                        self._1l11l11l_opy_ [2] = "2"
                        self.note.l1l1l1111l_opy_ = True
                        self.note.l11ll11l1_opy_ = "above"
                        self.note.l1ll11ll_opy_ = self._1l11l11l_opy_[2]
                        self.note.l1l1_opy_ = "start"
                self._111_opy_ = l111lll1l_opy_[content]
            if content in l1l1111ll_opy_:
                l11lll1l1_opy_ = True
                self.note.l1l1llll11_opy_(l11ll1l11_opy_[(self._1l11lll11_opy_, content, self._1lll1lll_opy_)][0])
                self.note.set_type(self._111_opy_)
                self.note.l1l111l1l_opy_(l1l111111_opy_[self._111_opy_] / 256 * self._1l1l1l111_opy_)
                self.note.l1l11ll11_opy_ = True
                self.note.l1ll1l11l_opy_(str(l1l1l1lll1_opy_))
                if l1ll11ll1l_opy_ == False:
                    l111lll11_opy_ = self._1l11l11ll_opy_ + l11ll1l11_opy_[(self._1l11lll11_opy_, content, self._1lll1lll_opy_)][1]
                    self.note.l11lllll_opy_(str(l111lll11_opy_))
                else:
                    self.note.l11lllll_opy_(l1ll11l_opy_)
                if l11111l11_opy_:
                    self.l11l11l_opy_.append([l11ll1l11_opy_[(self._1l11lll11_opy_, content, self._1lll1lll_opy_)][0], l111lll_opy_])
                else:
                    self.note.l1l1111_opy_(l11l11lll_opy_[(l11ll1l11_opy_[(self._1l11lll11_opy_, content, self._1lll1lll_opy_)][0], self._111lll1_opy_)])
                if len(self.l11l11l_opy_)> 0:
                    for l1l1lll1l_opy_ in self.l11l11l_opy_:
                        if l1l1lll1l_opy_[0] == l11ll1l11_opy_[(self._1l11lll11_opy_, content, self._1lll1lll_opy_)][0]:
                            self.note.l1l1111_opy_(l1l1lll1l_opy_[1])
                if self.l1ll1111ll_opy_ != 0:
                    self.note.l1l1lll1l1_opy_("3")
                    self.note.l1ll111ll1_opy_("2")
            if content == "dot" and self.l1ll1111ll_opy_ !=0:
                self.note.l1l111l1l_opy_(l1lll1l11l_opy_ * 2 / 3)
            if content in l1l1ll1l11_opy_:
                l1l1l11111_opy_ = True
                if self.note:
                    self.note.l11ll1ll1_opy_ = l1l1ll1l11_opy_[content]
                else:
                    return
            if l1l1ll_opy_ and self._1ll1ll1_opy_:
                self._1ll1ll1_opy_ = False
                if self._1l11l11l_opy_[0] == "1":
                    self.note.l1l11ll1l_opy_ = True
                    self.note.l1l1lll1_opy_ = "above"
                    self.note.l1111l111_opy_(self._1l11l11l_opy_[0])
                    self.note.l1l1111l_opy_ = "stop"
                elif self._1l11l11l_opy_[0] == "2":
                    self.note.l1l1l1111l_opy_ = True
                    self.note.l11ll11l1_opy_ = "above"
                    self.note.l1ll11ll_opy_ = self._1l11l11l_opy_[0]
                    self.note.l1l1_opy_ = "stop"
                self._1l11l11l_opy_[0] = "0"
            if content == "slur12" and self._111llll1_opy_ != "continue":
                self._1ll1ll1_opy_ = True
                if "1" not in self._1l11l11l_opy_:
                    self._1l11l11l_opy_ [0] = "1"
                    self.note.l1l11ll1l_opy_ = True
                    self.note.l1l1lll1_opy_ = "above"
                    self.note.l1111l111_opy_(self._1l11l11l_opy_[0])
                    self.note.l1l1111l_opy_ = "start"
                elif "2" not in self._1l11l11l_opy_:
                    self._1l11l11l_opy_ [0] = "2"
                    self.note.l1l1l1111l_opy_ = True
                    self.note.l11ll11l1_opy_ = "above"
                    self.note.l1ll11ll_opy_ = self._1l11l11l_opy_[0]
                    self.note.l1l1_opy_ = "start"
            if l1l1ll_opy_ and self._111llll1_opy_ == "stop":
                self._111llll1_opy_ = "no"
                if self._1l11l11l_opy_[1] == "1":
                    self.note.l1l11ll1l_opy_ = True
                    self.note.l1l1lll1_opy_ = "above"
                    self.note.l1111l111_opy_(self._1l11l11l_opy_[1])
                    self.note.l1l1111l_opy_ = "stop"
                elif self._1l11l11l_opy_[1] == "2":
                    self.note.l1l1l1111l_opy_ = True
                    self.note.l11ll11l1_opy_ = "above"
                    self.note.l1ll11ll_opy_ = self._1l11l11l_opy_[1]
                    self.note.l1l1_opy_ = "stop"
                self._1l11l11l_opy_[1] = "0"
            if content == "slur12" and self._111llll1_opy_ == "continue":
                self._111llll1_opy_ = "stop"
                if self._1l11l11l_opy_[1] == "1":
                    self.note.l1l11ll1l_opy_ = True
                    self.note.l1l1lll1_opy_ = "above"
                    self.note.l1111l111_opy_(self._1l11l11l_opy_[1])
                    self.note.l1l1111l_opy_ = "continue"
                elif self._1l11l11l_opy_[1] == "2":
                    self.note.l1l1l1111l_opy_ = True
                    self.note.l11ll11l1_opy_ = "above"
                    self.note.l1ll11ll_opy_ = self._1l11l11l_opy_[1]
                    self.note.l1l1_opy_ = "continue"
            if l1l1ll_opy_ and self._111llll1_opy_ == "continue":
                if self._1l11l11l_opy_[1] == "1":
                    self.note.l1l11ll1l_opy_ = True
                    self.note.l1l1lll1_opy_ = "above"
                    self.note.l1111l111_opy_(self._1l11l11l_opy_[1])
                    self.note.l1l1111l_opy_ = "continue"
                elif self._1l11l11l_opy_[1] == "2":
                    self.note.l1l1l1111l_opy_ = True
                    self.note.l11ll11l1_opy_ = "above"
                    self.note.l1ll11ll_opy_ = self._1l11l11l_opy_[1]
                    self.note.l1l1_opy_ = "continue"
            if content == "phrasing_slur":
                self._111llll1_opy_ = "continue"
                if "1" not in self._1l11l11l_opy_:
                    self._1l11l11l_opy_ [1] = "1"
                    self.note.l1l11ll1l_opy_ = True
                    self.note.l1l1lll1_opy_ = "above"
                    self.note.l1111l111_opy_(self._1l11l11l_opy_[1])
                    self.note.l1l1111l_opy_ = "start"
                elif "2" not in self._1l11l11l_opy_:
                    self._1l11l11l_opy_ [1] = "2"
                    self.note.l1l1l1111l_opy_ = True
                    self.note.l11ll11l1_opy_ = "above"
                    self.note.l1ll11ll_opy_ = self._1l11l11l_opy_[1]
                    self.note.l1l1_opy_ = "start"
            if content == "end_phrasing_slur":
                self._1llll1lll_opy_ = "no"
                if self._1l11l11l_opy_[2] == "1":
                    self.note.l1l11ll1l_opy_ = True
                    self.note.l1l1lll1_opy_ = "above"
                    self.note.l1111l111_opy_(self._1l11l11l_opy_[2])
                    self.note.l1l1111l_opy_ = "stop"
                if self._1l11l11l_opy_[2] == "2":
                    self.note.l1l1l1111l_opy_ = True
                    self.note.l11ll11l1_opy_ = "above"
                    self.note.l1ll11ll_opy_ = self._1l11l11l_opy_[2]
                    self.note.l1l1_opy_ = "stop"
                self._1l11l11l_opy_[2] = "0"
            if l1l1ll_opy_ and [self.note.step, self.note.l11lll11_opy_, self.note.l1l1ll1l1l_opy_] in self.l1l1l_opy_:
                self._1l1l1111_opy_ = False
                self.note.l1ll1lll1_opy_(True)
                self.note.l11ll1l1l_opy_("stop")
                #if [self.note.step, self.note.l11lll11_opy_, self.note.l1l1ll1l1l_opy_] in self.l1l1l_opy_:
                self.l1l1l_opy_.remove([self.note.step, self.note.l11lll11_opy_, self.note.l1l1ll1l1l_opy_])
            if content == "single_note_tie":
                self._1l1l1111_opy_ = True
                self.note.l1ll1lll1_opy_(True)
                self.note.l11ll1l1l_opy_("start")
                if [self.note.step, self.note.l11lll11_opy_, self.note.l1l1ll1l1l_opy_] not in self.l1l1l_opy_:
                    self.l1l1l_opy_.append([self.note.step, self.note.l11lll11_opy_, self.note.l1l1ll1l1l_opy_])
                else:
                    self.note.l11ll1l1l_opy_("stop-start")
            if content == "breath_mark":
                self.note.l1l1lllll_opy_(True)
            if content == "fermata":
                self.note.l1l1lll111_opy_(True)
            if content == "full_measure_in_accord":
                l1l1l1lll1_opy_ += 1
                l11llll1_opy_ = l11l11ll_opy_()
                l11llll1_opy_.l1ll111l11_opy_(True)
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l11llll1_opy_)
            if content == "part_measure_in_accord":
                l1l1l1lll1_opy_ += 1
                l11llll1_opy_ = l11l11ll_opy_()
                l11llll1_opy_.l1ll111l11_opy_(False)
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l11llll1_opy_)
            if content == "measure_division":
                l1l1l1lll1_opy_ = 1
            if content in l1l111_opy_:
                l1l11_opy_ = l1l11l1_opy_ ()
                l1ll1l11l1_opy_ = l11111lll_opy_()
                l1ll1l11l1_opy_.l11ll1l_opy_(content)
                l1l11_opy_.l11l111_opy_(l1ll1l11l1_opy_)
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l1l11_opy_)
            if content == "end_composition_double_bar":
                l1l1l11ll_opy_ = l1111lll1_opy_()
                l1l1l11ll_opy_.l1lll1lll1_opy_("right")
                l1l1l11ll_opy_.l1111l1ll_opy_("light-heavy")
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l1l1l11ll_opy_)
            if content == "end_measure_double_bar":
                l1ll1llll_opy_()
            if content == "begin_repeat":
                l1l1l11ll_opy_ = l1111lll1_opy_()
                l1l1l11ll_opy_.l1lll1lll1_opy_("left")
                l1l1l11ll_opy_.l1111l1ll_opy_("heavy-light")
                l1l1l11ll_opy_.l1lll1ll1l_opy_("forward")
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l1l1l11ll_opy_)
            if content == "end_repeat":
                l1l1l11ll_opy_ = l1111lll1_opy_()
                l1l1l11ll_opy_.l1lll1lll1_opy_("right")
                l1l1l11ll_opy_.l1111l1ll_opy_("light-heavy")
                l1l1l11ll_opy_.l1lll1ll1l_opy_("backward")
                if self.l1l11l111l_opy_ != "no":
                    l1l1l11ll_opy_.l1lllll11_opy_(True)
                    l1l1l11ll_opy_.l1llll1ll1_opy_(self.l1l11l111l_opy_)
                    l1l1l11ll_opy_.l1l1111lll_opy_("stop")
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l1l1l11ll_opy_)
            if content == "first_repeat":
                l1l1l11ll_opy_ = l1111lll1_opy_()
                l1l1l11ll_opy_.l1lll1lll1_opy_("left")
                l1l1l11ll_opy_.l1lllll11_opy_(True)
                l1l1l11ll_opy_.l1llll1ll1_opy_("1")
                self.l1l11l111l_opy_ = "1"
                l1l1l11ll_opy_.l1l1111lll_opy_("start")
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l1l1l11ll_opy_)
            if content == "second_repeat":
                l1l1l11ll_opy_ = l1111lll1_opy_()
                l1l1l11ll_opy_.l1lll1lll1_opy_("left")
                l1l1l11ll_opy_.l1lllll11_opy_(True)
                l1l1l11ll_opy_.l1llll1ll1_opy_("2")
                self.l1l11l111l_opy_ = "2"
                l1l1l11ll_opy_.l1l1111lll_opy_("start")
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l1l1l11ll_opy_)
            if content == "third_repeat":
                l1l1l11ll_opy_ = l1111lll1_opy_()
                l1l1l11ll_opy_.l1lll1lll1_opy_("left")
                l1l1l11ll_opy_.l1lllll11_opy_(True)
                l1l1l11ll_opy_.l1llll1ll1_opy_("3")
                self.l1l11l111l_opy_ = "3"
                l1l1l11ll_opy_.l1l1111lll_opy_("start")
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l1l1l11ll_opy_)
            if content == "fourth_repeat":
                l1l1l11ll_opy_ = l1111lll1_opy_()
                l1l1l11ll_opy_.l1lll1lll1_opy_("left")
                l1l1l11ll_opy_.l1lllll11_opy_(True)
                l1l1l11ll_opy_.l1llll1ll1_opy_("4")
                self.l1l11l111l_opy_ = "4"
                l1l1l11ll_opy_.l1l1111lll_opy_("start")
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l1l1l11ll_opy_)
            if content == "triplet_bloc":
                self.l11l1l1_opy_ = True
                l11l1l1_opy_ = l1l1ll1111_opy_()
                l11l1l1_opy_.l11lll_opy_(True)
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l11l1l1_opy_)
            if content == "end_triplet_bloc":
                self.l11l1l1_opy_ = False
                l11l1l1_opy_ = l1l1ll1111_opy_()
                l11l1l1_opy_.l11lll_opy_(False)
                l1ll11l1ll_opy_.l1l11ll_opy_[-(1+self._parts-self._1ll111_opy_)].l1lllll1_opy_[self._1l1l1l1l_opy_].l11l111_opy_(l11l1l1_opy_)
            if content not in l1l1l1l11_opy_ and content not in l111lll1l_opy_ and content not in l11ll1111_opy_ and content not in l1l1111ll_opy_ and content not in l1l1ll1l11_opy_ and content != "dot":
                l1l1ll_opy_ = False
                l11111l11_opy_ = False
                l1ll11ll1l_opy_ = False
                l11lll1l1_opy_ = False
                l1l1l11111_opy_ = False