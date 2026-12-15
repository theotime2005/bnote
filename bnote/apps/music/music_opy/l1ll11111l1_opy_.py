"""
Copyright (c)2021 eurobraille
This software is the proprietary of eurobraille and may not be copied,
distributed, published,or disclosed without express prior written permission.
"""
import xml.etree.ElementTree as l1lllll11ll_opy_
from xml.dom import minidom
from .l1l1ll111l1_opy_ import *
import time
import bnote.__init__ as version
class l1ll11lll11_opy_:
    def __init__ (self, l111111ll1_opy_, l1ll11l1ll_opy_):
        self._1llll1l111_opy_ = l111111ll1_opy_
        self._1lll11lll_opy_ = l1ll11l1ll_opy_
    def create_file(self, l1llll1l1l1_opy_):
        t1 = time.time()
        root = l1lllll11ll_opy_.Element("score-partwise")
        root.attrib = {"version":"4.0"}
        l1l1llll111_opy_ = l1lllll11ll_opy_.SubElement(root, "identification")
        l1l1l11l111_opy_ = l1lllll11ll_opy_.SubElement(l1l1llll111_opy_, "encoding")
        l1lll11llll_opy_ = l1lllll11ll_opy_.SubElement(l1l1l11l111_opy_, "software").text = "eurobraille b.note " + version.__version__
        l1l1l1lllll_opy_ = l1lllll11ll_opy_.SubElement(root, "defaults")
        l1l11ll111l_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1lllll_opy_, "scaling")
        l1ll1111l1l_opy_ = l1lllll11ll_opy_.SubElement(l1l11ll111l_opy_, "millimeters").text = "7"
        l1ll111lll1_opy_ = l1lllll11ll_opy_.SubElement(l1l11ll111l_opy_, "tenths").text = "40"
        l1lllll1111_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1lllll_opy_, "page-layout")
        l1lll1lllll_opy_ = l1lllll11ll_opy_.SubElement(l1lllll1111_opy_, "page-height").text = "1697.14"
        l1ll1l1l11l_opy_ = l1lllll11ll_opy_.SubElement(l1lllll1111_opy_, "page-width").text = "1200"
        l1ll1111lll_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1lllll_opy_, "page-margins")
        l1ll1111lll_opy_.attrib = {"type": "even"}
        l1lll11l1ll_opy_ = l1lllll11ll_opy_.SubElement(l1ll1111lll_opy_, "left-margin").text = "85"
        l1ll11l11l1_opy_ = l1lllll11ll_opy_.SubElement(l1ll1111lll_opy_, "right-margin").text = "85"
        l1l1ll1ll1l_opy_ = l1lllll11ll_opy_.SubElement(l1ll1111lll_opy_, "left-margin").text = "85"
        l1llll111l1_opy_ = l1lllll11ll_opy_.SubElement(l1ll1111lll_opy_, "left-margin").text = "85"
        l1ll1111lll_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1lllll_opy_, "page-margins")
        l1ll1111lll_opy_.attrib = {"type": "odd"}
        l1lll11l1ll_opy_ = l1lllll11ll_opy_.SubElement(l1ll1111lll_opy_, "left-margin").text = "85"
        l1ll11l11l1_opy_ = l1lllll11ll_opy_.SubElement(l1ll1111lll_opy_, "right-margin").text = "85"
        l1l1ll1ll1l_opy_ = l1lllll11ll_opy_.SubElement(l1ll1111lll_opy_, "left-margin").text = "85"
        l1llll111l1_opy_ = l1lllll11ll_opy_.SubElement(l1ll1111lll_opy_, "left-margin").text = "85"
        l1l1l1l11ll_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1lllll_opy_, "word-font")
        l1l1l1l11ll_opy_.attrib = {"font-family": "Edwin", "font-size": "10"}
        l1lll11111l_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1lllll_opy_, "lyric-font")
        l1lll11111l_opy_.attrib = {"font-family": "Times New Roman", "font-size": "10"}
        l1l1l1111l1_opy_ = False
        l1lllll1lll_opy_ = False
        for element in self._1lll11lll_opy_.l1l11ll_opy_:
            if element.t == "part":
                l1l11ll1l1l_opy_ = l1lllll11ll_opy_.SubElement(root, "part")
                l1l11ll1l1l_opy_.attrib = {"id":element.l1lll111l11_opy_}
                for l1l11ll1l1_opy_ in element.l1lllll1_opy_:
                    l1llll1111l_opy_ = l1lllll11ll_opy_.SubElement(l1l11ll1l1l_opy_, "measure")
                    l1llll1111l_opy_.attrib = {"number":str(l1l11ll1l1_opy_.l1llll1l1ll_opy_)}
                    l1l1lll1l1l_opy_ = False
                    l1ll1111l11_opy_ = False
                    l1l1lllll1l_opy_ = False
                    l1l1l1111ll_opy_ = False
                    l1lllll11l1_opy_ = False
                    l1l11l11l1_opy_ = False
                    l1l1lll1l11_opy_ = False
                    l1llll1lll1_opy_ = False
                    for event in l1l11ll1l1_opy_.l11l1l_opy_:
                        l1llll111ll_opy_ = False
                        if event.t == "attributes":
                            for l1ll11llll1_opy_ in event.l1l1lllll11_opy_:
                                if l1ll11llll1_opy_.t == "divisions":
                                    l1l1lll1l1l_opy_ = True
                                    l1ll11lll1l_opy_ = str(l1ll11llll1_opy_.l11111ll_opy_)
                                elif l1ll11llll1_opy_.t == "key":
                                    l1ll1111l11_opy_ = True
                                    l1lll11ll11_opy_ = str(l1ll11llll1_opy_.l1ll111l_opy_)
                                    l1l11llll1l_opy_ = l1ll11llll1_opy_.mode
                                elif l1ll11llll1_opy_.t == "time":
                                    l1l1lllll1l_opy_ = True
                                    l1l1lllllll_opy_ = l1ll11llll1_opy_.l1ll1l111_opy_
                                    l1l1l1l111l_opy_ = l1ll11llll1_opy_.l111l1ll1_opy_
                                    l1l1l1llll1_opy_ = l1ll11llll1_opy_.symbol
                                elif l1ll11llll1_opy_.t == "staves":
                                    l1l1l1111ll_opy_ = True
                                    l1ll1l1111l_opy_ = l1ll11llll1_opy_.l1ll11l1_opy_
                                elif l1ll11llll1_opy_.t == "clef":
                                    l1lllll11l1_opy_ = True
                                    l1ll111111l_opy_ = l1ll11llll1_opy_.sign
                                    l1llll11l11_opy_ = l1ll11llll1_opy_.line
                                    l1ll1ll11ll_opy_ = l1ll11llll1_opy_.l11l1ll_opy_
                                    l1ll1l11lll_opy_ = l1ll11llll1_opy_.l1ll1llllll_opy_
                                elif l1ll11llll1_opy_.t == "transpose":
                                    l1l11l11l1_opy_ = True
                                    l1lll11lll1_opy_ = str(l1ll11llll1_opy_.l1ll111l111_opy_)
                                    l1l1ll1llll_opy_ = str(l1ll11llll1_opy_.l1l1l111111_opy_)
                                    l1l1ll1111l_opy_ = str(l1ll11llll1_opy_.l1ll11ll111_opy_)
                                    l1l11lll11l_opy_ = l1ll11llll1_opy_.l1ll1lll11l_opy_
                                    l1ll11l1l1l_opy_ = l1ll11llll1_opy_.l1l1l1l1lll_opy_
                                elif l1ll11llll1_opy_.t == "measure-style":
                                    l1l1lll1l11_opy_ = True
                                    l1l1l11111l_opy_ = l1ll11llll1_opy_.l11llllll_opy_
                        else:
                            if l1l1lll1l1l_opy_ or l1ll1111l11_opy_ or l1l1lllll1l_opy_ or l1l1l1111ll_opy_ or l1lllll11l1_opy_ or l1l11l11l1_opy_ or l1l1lll1l11_opy_:
                                l1ll1111111_opy_ = l1lllll11ll_opy_.SubElement(l1llll1111l_opy_, "attributes")
                                if l1l1lll1l1l_opy_:
                                    l1l1l11l11l_opy_ = l1lllll11ll_opy_.SubElement(l1ll1111111_opy_, "divisions").text = l1ll11lll1l_opy_
                                    l1l1lll1l1l_opy_ = False
                                if l1ll1111l11_opy_:
                                    l1l1l11lll1_opy_ = l1lllll11ll_opy_.SubElement(l1ll1111111_opy_, "key")
                                    l1l1ll11111_opy_ = l1lllll11ll_opy_.SubElement(l1l1l11lll1_opy_, "fifths").text = l1lll11ll11_opy_
                                    if l1l11llll1l_opy_ !="no":
                                        l1lll111111_opy_ = l1lllll11ll_opy_.SubElement(l1l1l11lll1_opy_, "mode").text = l1l11llll1l_opy_
                                    l1ll1111l11_opy_ = False
                                if l1l1lllll1l_opy_:
                                    l1ll1lllll1_opy_ = l1lllll11ll_opy_.SubElement(l1ll1111111_opy_, "time")
                                    l1ll111l11l_opy_ = l1lllll11ll_opy_.SubElement(l1ll1lllll1_opy_, "beats").text = l1l1lllllll_opy_
                                    l1l1l1ll111_opy_ = l1lllll11ll_opy_.SubElement(l1ll1lllll1_opy_, "beat-type").text = l1l1l1l111l_opy_
                                    if l1l1l1llll1_opy_ != "no":
                                        l1ll1lllll1_opy_.attrib = {"symbol":l1l1l1llll1_opy_}
                                    l1l1lllll1l_opy_ = False
                                if l1l1l1111ll_opy_:
                                    l1l1lll1111_opy_ = l1lllll11ll_opy_.SubElement(l1ll1111111_opy_, "staves").text = l1ll1l1111l_opy_
                                    l1l1l1111ll_opy_ = False
                                if l1lllll11l1_opy_:
                                    l1l1l11l1ll_opy_ = l1lllll11ll_opy_.SubElement(l1ll1111111_opy_, "clef")
                                    l1l1ll1lll1_opy_ = l1lllll11ll_opy_.SubElement(l1l1l11l1ll_opy_, "sign").text = l1ll111111l_opy_
                                    l1ll1l11111_opy_ = l1lllll11ll_opy_.SubElement(l1l1l11l1ll_opy_, "line").text = l1llll11l11_opy_
                                    if l1ll1ll11ll_opy_ !="no":
                                        l1l1ll1l11l_opy_ = l1lllll11ll_opy_.SubElement(l1l1l11l1ll_opy_, "clef-octave-change").text = l1ll1ll11ll_opy_
                                    if l1ll1l11lll_opy_ !="no":
                                        l1lllll1l1l_opy_ = l1lllll11ll_opy_.SubElement(l1l1l11l1ll_opy_, "braille-clef").text = l1ll1l11lll_opy_
                                    l1lllll11l1_opy_ = False
                                if l1l11l11l1_opy_:
                                    l1l1ll1l1ll_opy_ = l1lllll11ll_opy_.SubElement(l1ll1111111_opy_, "transpose")
                                    l1lll1l1lll_opy_ = l1lllll11ll_opy_.SubElement(l1l1ll1l1ll_opy_, "diatonic").text = l1lll11lll1_opy_
                                    l1l11ll1ll1_opy_ = l1lllll11ll_opy_.SubElement(l1l1ll1l1ll_opy_, "chromatic").text = l1l1ll1llll_opy_
                                    l1ll1lll111_opy_ = l1lllll11ll_opy_.SubElement(l1l1ll1l1ll_opy_, "octave-change").text = l1l1ll1111l_opy_
                                    if l1l11lll11l_opy_:
                                        l1ll11111ll_opy_ = l1lllll11ll_opy_.SubElement(l1l1ll1l1ll_opy_, "double")
                                        if l1ll11l1l1l_opy_ != "":
                                            l1ll11111ll_opy_.attrib = {"above": l1ll11l1l1l_opy_}
                                    l1l11l11l1_opy_ = False
                                if l1l1lll1l11_opy_:
                                    l1l11llll11_opy_ = l1lllll11ll_opy_.SubElement(l1ll1111111_opy_, "measure-style")
                                    l1l1ll11l11_opy_ = l1lllll11ll_opy_.SubElement(l1l11llll11_opy_, "multiple-rest").text = l1l1l11111l_opy_
                        if event.t == "note":
                            l1lll1ll1ll_opy_ = False
                            l1lll11ll1l_opy_ = l1lllll11ll_opy_.SubElement(l1llll1111l_opy_, "note")
                            if event.l1lllll111_opy_:
                                l1llll11ll1_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "grace")
                                if event.l1111l11l_opy_ !="missing":
                                    l1llll11ll1_opy_.attrib = {"slash": event.l1111l11l_opy_}
                            if event.l1l11ll11_opy_:
                                l1l11lllll1_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "chord")
                            if event.step !="no":
                                l1llll11111_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "pitch")
                                l1l1l1l1111_opy_ = l1lllll11ll_opy_.SubElement(l1llll11111_opy_, "step").text = l1llllll11l_opy_[event.step]
                            if event.l11lll11_opy_ !="no":
                                l1ll1l11l1l_opy_ = l1lllll11ll_opy_.SubElement(l1llll11111_opy_, "alter").text = l1lll1111ll_opy_[event.l11lll11_opy_]
                            if event.l1l1ll1l1l_opy_ !=100:
                                l1l11ll11l1_opy_ = l1lllll11ll_opy_.SubElement(l1llll11111_opy_, "octave").text = str(event.l1l1ll1l1l_opy_)
                            if event.rest:
                                l1l1llll1ll_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "rest")
                            if event.l1lll1l11l_opy_ != 0:
                                l1lll1l111l_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "duration").text = str(event.l1lll1l11l_opy_)
                            if event.l1lll1ll11l_opy_:
                                l1lll1l11l1_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "tie")
                                if event.l1llll1llll_opy_ in ["start", "stop"]:
                                    l1lll1l11l1_opy_.attrib = {"type": event.l1llll1llll_opy_}
                                elif event.l1llll1llll_opy_ == "stop-start":
                                    l1lll1l11l1_opy_.attrib = {"type":"stop"}
                                    l1lll1l11l1_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "tie")
                                    l1lll1l11l1_opy_.attrib = {"type": "start"}
                            if event.l1lll111l1l_opy_ != 0:
                                l1l11lll1l1_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "voice").text = str(event.l1lll111l1l_opy_)
                            if event.type !="no":
                                l1lll111ll1_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "type").text = l1ll11l1l11_opy_[event.type]
                            if event.dot:
                                l1l1lll11ll_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "dot")
                            if event.l1l1lll1l_opy_ != "no":
                                l1ll1ll11l1_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "accidental").text = event.l1l1lll1l_opy_
                            if event.l1l1l111l1l_opy_ !=0 and event.l1l1l111l11_opy_ != 0:
                                l1llll11lll_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "time-modification")
                                l1llll1ll1l_opy_ = l1lllll11ll_opy_.SubElement(l1llll11lll_opy_, "actual-notes").text = str(event.l1l1l111l1l_opy_)
                                l1llll1ll11_opy_ = l1lllll11ll_opy_.SubElement(l1llll11lll_opy_, "normal-notes").text = str(event.l1l1l111l11_opy_)
                            if event.l1llll1l11l_opy_ !="no":
                                l1ll1l1lll1_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "staff").text = str(event.l1llll1l11l_opy_)
                            if event.l1lll1ll11l_opy_:
                                if not l1lll1ll1ll_opy_:
                                    l1l1l1l1l1l_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "notations")
                                    l1lll1ll1ll_opy_ = True
                                l1l1ll1l1l1_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1l1l1l_opy_, "tied")
                                if event.l1llll1llll_opy_ in ["start", "stop"]:
                                    l1l1ll1l1l1_opy_.attrib = {"type": event.l1llll1llll_opy_}
                                elif event.l1llll1llll_opy_ == "stop-start":
                                    l1l1ll1l1l1_opy_.attrib = {"type": "stop"}
                                    l1l1ll1l1l1_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1l1l1l_opy_, "tied")
                                    l1l1ll1l1l1_opy_.attrib = {"type": "start"}
                            if event.l1l11ll1l_opy_:
                                if not l1lll1ll1ll_opy_:
                                    l1l1l1l1l1l_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "notations")
                                    l1lll1ll1ll_opy_ = True
                                l1ll11ll11l_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1l1l1l_opy_, "slur")
                                if event.l1l1111l_opy_ !="no":
                                    l1ll11ll11l_opy_.attrib = {"type":event.l1l1111l_opy_}
                                if event.l1ll111llll_opy_ !="no":
                                    l1ll11ll11l_opy_.attrib.update ({"number":event.l1ll111llll_opy_})
                                if event.l1l1lll1_opy_ !="no":
                                    l1ll11ll11l_opy_.attrib.update ({"placement":event.l1l1lll1_opy_})
                            if event.l1l1l1111l_opy_:
                                if not l1lll1ll1ll_opy_:
                                    l1l1l1l1l1l_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "notations")
                                    l1lll1ll1ll_opy_ = True
                                l1ll11ll11l_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1l1l1l_opy_, "slur")
                                if event.l1l1_opy_ !="no":
                                    l1ll11ll11l_opy_.attrib = {"type":event.l1l1_opy_}
                                if event.l1ll11ll_opy_ !="no":
                                    l1ll11ll11l_opy_.attrib.update ({"number":event.l1ll11ll_opy_})
                                if event.l11ll11l1_opy_ !="no":
                                    l1ll11ll11l_opy_.attrib.update ({"placement":event.l11ll11l1_opy_})
                            if event.l11ll1ll1_opy_ !="no":
                                if not l1lll1ll1ll_opy_:
                                    l1l1l1l1l1l_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "notations")
                                    l1lll1ll1ll_opy_ = True
                                l1ll1l111l1_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1l1l1l_opy_, "technical")
                                l1ll11l1lll_opy_ = l1lllll11ll_opy_.SubElement(l1ll1l111l1_opy_, "fingering").text = event.l11ll1ll1_opy_
                            if event.l1ll111l1_opy_:
                                if not l1lll1ll1ll_opy_:
                                    l1l1l1l1l1l_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "notations")
                                    l1lll1ll1ll_opy_ = True
                                l1ll111ll1l_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1l1l1l_opy_, "articulations")
                                l1ll1ll1111_opy_ = l1lllll11ll_opy_.SubElement(l1ll111ll1l_opy_, "staccato")
                            if event.l1l111ll1l_opy_:
                                if not l1lll1ll1ll_opy_:
                                    l1l1l1l1l1l_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "notations")
                                    l1lll1ll1ll_opy_ = True
                                l1ll111ll1l_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1l1l1l_opy_, "articulations")
                                l1l11llllll_opy_ = l1lllll11ll_opy_.SubElement(l1ll111ll1l_opy_, "staccatissimo")
                            if event.l1llll1111_opy_:
                                if not l1lll1ll1ll_opy_:
                                    l1l1l1l1l1l_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "notations")
                                    l1lll1ll1ll_opy_ = True
                                l1ll111ll1l_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1l1l1l_opy_, "articulations")
                                l1l1l1ll11l_opy_ = l1lllll11ll_opy_.SubElement(l1ll111ll1l_opy_, "accent")
                            if event.l1ll1ll_opy_:
                                if not l1lll1ll1ll_opy_:
                                    l1l1l1l1l1l_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "notations")
                                    l1lll1ll1ll_opy_ = True
                                l1ll111ll1l_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1l1l1l_opy_, "articulations")
                                l1ll111l1l1_opy_ = l1lllll11ll_opy_.SubElement(l1ll111ll1l_opy_, "strong-accent")
                            if event.l111111_opy_:
                                if not l1lll1ll1ll_opy_:
                                    l1l1l1l1l1l_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "notations")
                                    l1lll1ll1ll_opy_ = True
                                l1ll111ll1l_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1l1l1l_opy_, "articulations")
                                l1ll111l1ll_opy_ = l1lllll11ll_opy_.SubElement(l1ll111ll1l_opy_, "tenuto")
                            if event.l1ll1l1ll1l_opy_:
                                if not l1lll1ll1ll_opy_:
                                    l1l1l1l1l1l_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "notations")
                                    l1lll1ll1ll_opy_ = True
                                l1ll111ll1l_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1l1l1l_opy_, "articulations")
                                l1ll11ll1ll_opy_ = l1lllll11ll_opy_.SubElement(l1ll111ll1l_opy_, "breath-mark")
                            if event.l1l1l1l11l1_opy_:
                                if not l1lll1ll1ll_opy_:
                                    l1l1l1l1l1l_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "notations")
                                    l1lll1ll1ll_opy_ = True
                                l1l1lll11l1_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1l1l1l_opy_, "fermata")
                            if event.l1111ll1_opy_:
                                if not l1lll1ll1ll_opy_:
                                    l1l1l1l1l1l_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "notations")
                                    l1lll1ll1ll_opy_ = True
                                l1l1llllll1_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1l1l1l_opy_, "ornaments")
                                l1ll1ll1lll_opy_ = l1lllll11ll_opy_.SubElement(l1l1llllll1_opy_, "trill-mark")
                            if event.l1111111l_opy_:
                                if not l1lll1ll1ll_opy_:
                                    l1l1l1l1l1l_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "notations")
                                    l1lll1ll1ll_opy_ = True
                                l1l1llllll1_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1l1l1l_opy_, "ornaments")
                                l1l1ll11ll1_opy_ = l1lllll11ll_opy_.SubElement(l1l1llllll1_opy_, "inverted-mordent")
                                l1l1ll11ll1_opy_.attrib = {"placement": event.l1ll1llll11_opy_}
                                l1l1ll11ll1_opy_.attrib = {"long": event.l1l11lll1l_opy_}
                            if event.l1l1l11lll_opy_:
                                if not l1lll1ll1ll_opy_:
                                    l1l1l1l1l1l_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "notations")
                                    l1lll1ll1ll_opy_ = True
                                l1l1llllll1_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1l1l1l_opy_, "ornaments")
                                l1l1l111lll_opy_ = l1lllll11ll_opy_.SubElement(l1l1llllll1_opy_, "mordent")
                                l1l1l111lll_opy_.attrib = {"placement": event.l1llllll111_opy_}
                                l1l1l111lll_opy_.attrib = {"long": event.l111l1111_opy_}
                            if event.l1l1l111l_opy_ or (not l1llll1l1l1_opy_ and event.l11ll1_opy_):
                                if not l1lll1ll1ll_opy_:
                                    l1l1l1l1l1l_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "notations")
                                    l1lll1ll1ll_opy_ = True
                                l1lll1l1111_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1l1l1l_opy_, "arpeggiate")
                                if event.l1lll11l11l_opy_ == "down" or (not l1llll1l1l1_opy_ and event.l1l11ll1l11_opy_ == "down"):
                                    l1lll1l1111_opy_.attrib = {"direction": "down"}
                            if l1llll1l1l1_opy_ and event.l11ll1_opy_:
                                if not l1lll1ll1ll_opy_:
                                    l1l1l1l1l1l_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "notations")
                                    l1lll1ll1ll_opy_ = True
                                l1ll1l1ll11_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1l1l1l_opy_, "two-hands-arpeggiate")
                                if event.l1l11ll1l11_opy_ == "down":
                                    l1ll1l1ll11_opy_.attrib = {"direction": "down"}
                            if event.text != "":
                                l1ll11l1111_opy_ = l1lllll11ll_opy_.SubElement(l1lll11ll1l_opy_, "lyric")
                                l1ll11lllll_opy_ = l1lllll11ll_opy_.SubElement(l1ll11l1111_opy_, "syllabic").text = event.l1lll1lll11_opy_
                                l1l1l1lll1l_opy_ = l1lllll11ll_opy_.SubElement(l1ll11l1111_opy_, "text").text = event.text
                        elif event.t == "direction":
                            l1l1l1lll11_opy_ = l1lllll11ll_opy_.SubElement(l1llll1111l_opy_, "direction")
                            if event.l1l11lll111_opy_ != "no":
                                l1l1l1lll11_opy_.attrib = {"placement": event.l1l11lll111_opy_}
                            for l1ll11llll1_opy_ in event.l1ll1l1l111_opy_:
                                if l1ll11llll1_opy_.t == "dynamics":
                                    l1l1lll1lll_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1lll11_opy_, "direction-type")
                                    l1l1ll1ll11_opy_ = l1lllll11ll_opy_.SubElement(l1l1lll1lll_opy_, "dynamics")
                                    l1l1lll1ll1_opy_ = l1lllll11ll_opy_.SubElement(l1l1ll1ll11_opy_, l1ll11llll1_opy_.l1ll1l11l1_opy_)
                                if l1ll11llll1_opy_.t == "pedal":
                                    l1l1lll1lll_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1lll11_opy_, "direction-type")
                                    l1ll11l1ll1_opy_ = l1lllll11ll_opy_.SubElement(l1l1lll1lll_opy_, "pedal")
                                    l1ll11l1ll1_opy_.attrib = {"type":l1ll11llll1_opy_.l1ll1l11l11_opy_}
                                if l1ll11llll1_opy_.t == "wedge":
                                    l1l1lll1lll_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1lll11_opy_, "direction-type")
                                    l1l1lll111l_opy_ = l1lllll11ll_opy_.SubElement(l1l1lll1lll_opy_, "wedge")
                                    l1l1lll111l_opy_.attrib = {"type":l1ll11llll1_opy_.l1l1llll1l1_opy_}
                                if l1ll11llll1_opy_.t == "metronome":
                                    l1l1lll1lll_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1lll11_opy_, "direction-type")
                                    l1l1l1l1l11_opy_ = l1lllll11ll_opy_.SubElement(l1l1lll1lll_opy_, "metronome")
                                    if l1ll11llll1_opy_.l1l1lll1ll_opy_ != "no":
                                        l1l11ll1lll_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1l1l11_opy_, "beat-unit").text = l1ll11llll1_opy_.l1l1lll1ll_opy_
                                    if l1ll11llll1_opy_.l1l11lll1ll_opy_:
                                        l1l11ll1lll_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1l1l11_opy_, "beat-unit-dot")
                                    if l1ll11llll1_opy_.l1l1l11l1_opy_ != "no":
                                        l1lll1l1ll1_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1l1l11_opy_, "per-minute").text = l1ll11llll1_opy_.l1l1l11l1_opy_
                                if l1ll11llll1_opy_.t == "sound":
                                    l1l1ll11lll_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1lll11_opy_, "sound")
                                    if l1ll11llll1_opy_.l1l1l111ll1_opy_ != "no":
                                        l1l1ll11lll_opy_.attrib = {"tempo":l1ll11llll1_opy_.l1l1l111ll1_opy_}
                                    if l1ll11llll1_opy_.l1ll1llll1l_opy_ != "no":
                                        l1l1ll11lll_opy_.attrib = {"tempo":l1ll11llll1_opy_.l1ll1llll1l_opy_}
                                if l1ll11llll1_opy_.t == "words":
                                    l1l1lll1lll_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1lll11_opy_, "direction-type")
                                    l1lll1l11ll_opy_ = l1lllll11ll_opy_.SubElement(l1l1lll1lll_opy_, "words").text = l1ll11llll1_opy_.words
                            if event.l1llll1l11l_opy_ != 1:
                                l1l1llll11l_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1lll11_opy_, "staff").text = str(event.l1llll1l11l_opy_)
                        elif event.t == "backup":
                            l1lll11l1l1_opy_ = l1lllll11ll_opy_.SubElement(l1llll1111l_opy_, "backup")
                            l1lll1l111l_opy_ = l1lllll11ll_opy_.SubElement(l1lll11l1l1_opy_, "duration").text = str(event.l1lll1l11l_opy_)
                        elif event.t == "barline":
                            l1lll1ll111_opy_ = l1lllll11ll_opy_.SubElement(l1llll1111l_opy_, "barline")
                            if event.location != "no":
                                l1lll1ll111_opy_.attrib = {"location":event.location}
                            if event.l1lllll1l11_opy_ != "no":
                                l1l11ll11ll_opy_ = l1lllll11ll_opy_.SubElement(l1lll1ll111_opy_, "bar-style").text = event.l1lllll1l11_opy_
                            if event.l1ll111ll11_opy_:
                                l1lll1l1l1l_opy_ = l1lllll11ll_opy_.SubElement(l1lll1ll111_opy_, "ending")
                                if event.l1l11l111l_opy_ != "no":
                                    l1lll1l1l1l_opy_.attrib = {"number": event.l1l11l111l_opy_}
                                if event.l1ll1l111ll_opy_ != "no":
                                    l1lll1l1l1l_opy_.attrib.update({"type": event.l1ll1l111ll_opy_})
                            if event.repeat != "no":
                                l1lll111lll_opy_ = l1lllll11ll_opy_.SubElement(l1lll1ll111_opy_, "repeat")
                                l1lll111lll_opy_.attrib = {"direction":event.repeat}
                        elif event.t == "print":
                            l1ll1l1l1l1_opy_ = l1lllll11ll_opy_.SubElement(l1llll1111l_opy_, "print")
                            if event.l1l1l11llll_opy_ != "no":
                                l1ll1l1l1l1_opy_.attrib = {"new-system":event.l1l1l11llll_opy_}
                        elif event.t == "sound":
                            l1l1ll11lll_opy_ = l1lllll11ll_opy_.SubElement(l1llll1111l_opy_, "sound")
                            if event.l1l1l111ll1_opy_ != "no":
                                l1l1ll11lll_opy_.attrib = {"tempo":event.l1l1l111ll1_opy_}
                            if event.l1ll1llll1l_opy_ != "no":
                                l1l1ll11lll_opy_.attrib = {"tempo":event.l1ll1llll1l_opy_}
                        elif l1llll1l1l1_opy_ and event.t == "karaoke":
                            l1ll1lll1ll_opy_ = l1lllll11ll_opy_.SubElement(l1llll1111l_opy_, "karaoke").text = event.l1llll11l1_opy_
            elif element.t == "part-list":
                l1ll1l1l1ll_opy_ = l1lllll11ll_opy_.SubElement(root, "part-list")
                for l1lll1111l_opy_ in element.l1ll_opy_:
                    l1lll1lll1l_opy_ = l1lllll11ll_opy_.SubElement(l1ll1l1l1ll_opy_, "score-part")
                    if l1lll1111l_opy_.l1lll111l11_opy_ != "no":
                        l1lll1lll1l_opy_.attrib = {"id":l1lll1111l_opy_.l1lll111l11_opy_}
                    if l1lll1111l_opy_.l1lll1l1l1_opy_ != "no":
                        l1llll11l1l_opy_ = l1lllll11ll_opy_.SubElement(l1lll1lll1l_opy_, "part-name").text = l1lll1111l_opy_.l1lll1l1l1_opy_
                    if l1lll1111l_opy_.l1l11l1l11_opy_ != "no":
                        l1ll11l111l_opy_ = l1lllll11ll_opy_.SubElement(l1lll1lll1l_opy_, "part-abbreviation").text = l1lll1111l_opy_.l1l11l1l11_opy_
                    if l1lll1111l_opy_.l1l1l11ll11_opy_ != "no":
                        l1l1l1ll1ll_opy_ = l1lllll11ll_opy_.SubElement(l1lll1lll1l_opy_, "score-instrument")
                        l1l1l1ll1ll_opy_.attrib = {"id":l1lll1111l_opy_.l1l1l11ll11_opy_}
                    if l1lll1111l_opy_.l1lll_opy_ != "no":
                        l1ll11l11ll_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1ll1ll_opy_, "instrument-name").text = l1lll1111l_opy_.l1lll_opy_
                    if l1lll1111l_opy_.l1lll1ll1l1_opy_ != "no" or l1lll1111l_opy_.l1l1ll1l111_opy_ != "no":
                        l1ll1ll1l11_opy_ = l1lllll11ll_opy_.SubElement(l1lll1lll1l_opy_, "midi-device")
                        l1ll1ll1l11_opy_.attrib = {"id":l1lll1111l_opy_.l1lll1ll1l1_opy_, "port":l1lll1111l_opy_.l1l1ll1l111_opy_}
                    if l1lll1111l_opy_.l1lll1111l1_opy_ != "no":
                        l1l1ll111ll_opy_ = l1lllll11ll_opy_.SubElement(l1lll1lll1l_opy_, "midi-instrument")
                        l1l1ll111ll_opy_.attrib = {"id":l1lll1111l_opy_.l1lll1111l1_opy_}
                    if l1lll1111l_opy_.l11l1lll_opy_ != "no":
                        l1ll1l11ll1_opy_ = l1lllll11ll_opy_.SubElement(l1l1ll111ll_opy_, "midi-channel").text = l1lll1111l_opy_.l11l1lll_opy_
                    if l1lll1111l_opy_.l1ll1ll1l1_opy_ != "no":
                        l1l1l11l1l1_opy_ = l1lllll11ll_opy_.SubElement(l1l1ll111ll_opy_, "midi-program").text = l1lll1111l_opy_.l1ll1ll1l1_opy_
                    if l1lll1111l_opy_.l1l111ll_opy_ != "no":
                        l1lll11l111_opy_ = l1lllll11ll_opy_.SubElement(l1l1ll111ll_opy_, "volume").text = l1lll1111l_opy_.l1l111ll_opy_
                    if l1lll1111l_opy_.l11ll11l_opy_ != "no":
                        l1ll1l1llll_opy_ = l1lllll11ll_opy_.SubElement(l1l1ll111ll_opy_, "pan").text = l1lll1111l_opy_.l11ll11l_opy_
                    if l1lll1111l_opy_.l1ll1lll1l1_opy_ == True and l1llll1l1l1_opy_:
                        l1lll1llll1_opy_ = l1lllll11ll_opy_.SubElement(l1lll1lll1l_opy_, "braille-ascending-chords").text = "1"
                    elif l1lll1111l_opy_.l1ll1lll1l1_opy_ == False and l1llll1l1l1_opy_:
                        l1lll1llll1_opy_ = l1lllll11ll_opy_.SubElement(l1lll1lll1l_opy_, "braille-ascending-chords").text = "-1"
                    else:
                        if l1llll1l1l1_opy_:
                            l1lll1llll1_opy_ = l1lllll11ll_opy_.SubElement(l1lll1lll1l_opy_, "braille-ascending-chords").text = l1lll1111l_opy_.l1ll1lll1l1_opy_
            elif element.t == "credit":
                l1l1ll11l1l_opy_ = l1lllll11ll_opy_.SubElement(root, "credit")
                l1l1ll11l1l_opy_.attrib = {"page":"1"}
                if element.l1ll1111ll1_opy_ !="no":
                    l1lllll111l_opy_ = l1lllll11ll_opy_.SubElement(l1l1ll11l1l_opy_, "credit-type").text = element.l1ll1111ll1_opy_
                    if element.l1ll1111ll1_opy_ == "title":
                        l1lllll1ll1_opy_ = l1lllll11ll_opy_.SubElement(l1l1ll11l1l_opy_, "credit-words", attrib={"default-x": "600", "default-y": "1611", "justify": "center", "valign": "top", "font-size": "22"}).text = element.l1ll1ll1ll1_opy_
                    elif element.l1ll1111ll1_opy_ == "subtitle":
                        l1lllll1ll1_opy_ = l1lllll11ll_opy_.SubElement(l1l1ll11l1l_opy_, "credit-words", attrib={"default-x": "600", "default-y": "1554", "justify": "center", "valign": "top", "font-size": "16"}).text = element.l1ll1ll1ll1_opy_
                    elif element.l1ll1111ll1_opy_ == "composer":
                        l1lllll1ll1_opy_ = l1lllll11ll_opy_.SubElement(l1l1ll11l1l_opy_, "credit-words", attrib={"default-x": "1114", "default-y": "1508", "justify": "right", "valign": "bottom"}).text = element.l1ll1ll1ll1_opy_
                    elif element.l1ll1111ll1_opy_ == "lyricist":
                        l1lllll1ll1_opy_ = l1lllll11ll_opy_.SubElement(l1l1ll11l1l_opy_, "credit-words", attrib={"default-x": "85", "default-y": "1508", "justify": "left", "valign": "bottom"}).text = element.l1ll1ll1ll1_opy_
                else:
                    l1lllll1ll1_opy_ = l1lllll11ll_opy_.SubElement(l1l1ll11l1l_opy_, "credit-words").text = element.l1ll1ll1ll1_opy_
            elif element.t == "work":
                if not l1l1l1111l1_opy_ and not l1lllll1lll_opy_:
                    l1ll1ll111l_opy_ = l1lllll11ll_opy_.SubElement(root, "work")
                if element.l1l11ll1111_opy_ !="no":
                    l1l1l1111l1_opy_ = True
                    l1l11ll1111_opy_ = element.l1l11ll1111_opy_
                if element.l1lll1l1l11_opy_ !="no":
                    l1lllll1lll_opy_ = True
                    l1lll1l1l11_opy_ = element.l1lll1l1l11_opy_
            elif l1llll1l1l1_opy_ and element.t == "braille-global":
                l1l1l1ll1l1_opy_ = l1lllll11ll_opy_.SubElement(root, "braille-global")
                for event in element.l1ll11ll1l1_opy_:
                    if event.t == "global-key":
                        l1l1l11lll1_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1ll1l1_opy_, "global-key")
                        l1l1ll11111_opy_ = l1lllll11ll_opy_.SubElement(l1l1l11lll1_opy_, "global-fifths").text = str(event.l1ll111l_opy_)
                    if event.t == "global-time":
                        l1ll1lllll1_opy_ = l1lllll11ll_opy_.SubElement(l1l1l1ll1l1_opy_, "global-time")
                        l1ll111l11l_opy_ = l1lllll11ll_opy_.SubElement(l1ll1lllll1_opy_, "global-beats").text = event.l1ll1l111_opy_
                        l1l1l1ll111_opy_ = l1lllll11ll_opy_.SubElement(l1ll1lllll1_opy_, "global-beat-type").text = event.l111l1ll1_opy_
                        if event.symbol != "no":
                            l1ll1lllll1_opy_.attrib = {"symbol": event.symbol}
        if l1l1l1111l1_opy_:
            l1ll1ll1l1l_opy_ = l1lllll11ll_opy_.SubElement(l1ll1ll111l_opy_, "work-number").text = l1l11ll1111_opy_
        if l1lllll1lll_opy_:
            l1l1l11ll1l_opy_ = l1lllll11ll_opy_.SubElement(l1ll1ll111l_opy_, "work-title").text = l1lll1l1l11_opy_
        l1l1l1l1ll1_opy_ = minidom.parseString(l1lllll11ll_opy_.tostring(root)).toprettyxml(indent="   ", encoding="UTF-8", standalone="")
        self._1llll1l111_opy_ (l1l1l1l1ll1_opy_)
        l111l1l1l_opy_ = time.time()
        if l1llll1l1l1_opy_:
            print("temps model to bxml", l111l1l1l_opy_-t1)
        else:
            print("temps model to musicxml", l111l1l1l_opy_ - t1)