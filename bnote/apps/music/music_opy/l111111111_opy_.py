"""
Copyright (c)2021 eurobraille
This software is the proprietary of eurobraille and may not be copied,
distributed, published,or disclosed without express prior written permission.
"""
from .l1llllll11l1_opy_ import *
from .l1l11111l11_opy_ import *
from .l11l1l11111_opy_ import l11l1l1ll1l_opy_
class l111111lll_opy_:
    def __init__(self, lou, l11111l11l_opy_, l11111111l_opy_):
        self.lou = lou
        self._1lllllll11_opy_ = l11111l11l_opy_
        self.l11111111l_opy_ = l11111111l_opy_
        self._1llll1l111_opy_ = None
    def l1111l1l1ll_opy_(self, line):
        text = line.replace('\n', '')
        text = text.replace(' ', '\u2800')
        if len(text) > 0:
            text = self.lou.to_text_8(text)
            self._1llll1l111_opy_(text)
    def l1111111ll_opy_(self, l111111ll1_opy_, encoding=None):
        self._1llll1l111_opy_ = l111111ll1_opy_
        l1ll11l1ll_opy_ = l1l11ll1_opy_()
        l1llllll11l1_opy_ = l1llllll1l11_opy_(self.lou, self._1lllllll11_opy_, self.l11111111l_opy_)
        l1llllll11l1_opy_.l1111111ll_opy_(l1ll11l1ll_opy_)
        l1llllll11ll_opy_ = l1l111111l1_opy_(l1ll11l1ll_opy_)
        l1llllll11ll_opy_.l11lllll111_opy_()
        l1llllll11ll_opy_.l1l1111ll1l_opy_()
        l11l1l11111_opy_ = l11l1l1ll1l_opy_(self.lou, self.l1111l1l1ll_opy_, l1ll11l1ll_opy_, (self.l11111111l_opy_, 'music_xml'))
        l11l1l11111_opy_.l11l1lll111_opy_()
        return l1ll11l1ll_opy_