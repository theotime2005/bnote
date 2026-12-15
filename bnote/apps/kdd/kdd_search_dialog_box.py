"""
 bnote project
 Author : Eurobraille
 Date : 2025-04-23
 Licence : Ce fichier est libre de droit. Vous pouvez le modifier et le redistribuer à votre guise.
"""

import time
import requests

from collections import OrderedDict
from pathlib import Path
from typing import List, Tuple
from bnote import ui
from bnote.apps.fman.file_manager import BNOTE_FOLDER
from bnote.apps.kdd.kdd_api import KddApi


# Nombre de publications qui vont être récupérées pour construire la ui.UiListBox avec les résultats.
MAX_PUBLICATION_COUNT = 100


class KddBookSearchDialogBox(ui.UiDialogBox):
    def __init__(
        self,
        is_kdd_simplified_search,
        exec_show_annotation,
        exec_download,
        exec_display_error_dialog,
        exec_cancel_kdd_dialog,
    ):
        self.__is_kdd_simplified_search = is_kdd_simplified_search
        self._exec_display_error_dialog = exec_display_error_dialog

        self._result = OrderedDict()
        # This ui list box will be updated, once the search button is pressed.
        self._result_listbox = ui.UiListBox(
            name=_("result"), value=("result", list(self._result.keys()))
        )

        if self.__is_kdd_simplified_search:
            item_list = [
                ui.UiEditBox(
                    name=_("search for authors, titles and abstracts"),
                    value=("search", ""),
                ),
                ui.UiButton(
                    name=_("&search"), action=self._exec_search, is_auto_close=False
                ),
                self._result_listbox,
                ui.UiButton(
                    name=_("&annotation"),
                    action=exec_show_annotation,
                    is_auto_close=False,
                ),
                ui.UiButton(
                    name=_("&download"), action=exec_download, is_auto_close=False
                ),
                ui.UiButton(name=_("&close"), action=exec_cancel_kdd_dialog),
            ]
        else:
            item_list = [
                ui.UiEditBox(name=_("title"), value=("title", "")),
                ui.UiEditBox(name=_("author"), value=("author", "")),
                ui.UiEditBox(name=_("editor"), value=("editor", "")),
                ui.UiEditBox(name=_("annotation"), value=("annotation", "")),
                ui.UiButton(
                    name=_("&search"), action=self._exec_search, is_auto_close=False
                ),
                self._result_listbox,
                ui.UiButton(
                    name=_("&annotation"),
                    action=exec_show_annotation,
                    is_auto_close=False,
                ),
                ui.UiButton(
                    name=_("&download"), action=exec_download, is_auto_close=False
                ),
                ui.UiButton(name=_("&close"), action=exec_cancel_kdd_dialog),
            ]
        kwargs = {
            "name": _("Kdd book"),
            "item_list": item_list,
            "action_cancelable": exec_cancel_kdd_dialog,
        }
        super().__init__(**kwargs)

    def _exec_search(self):
        values = self.get_values()
        request_media_knihy = KddApi().factory_create("ns0:requestMediaKnihy")
        request_media_knihy.maxResults = MAX_PUBLICATION_COUNT

        if "title" in values:
            request_media_knihy.findNazev = values["title"]  # Name
        if "author" in values:
            request_media_knihy.findAutor = values["author"]  # Author
        if "editor" in values:
            request_media_knihy.findNakladatelstvi = values[
                "editor"
            ]  # Publishing house
        if "annotation" in values:
            request_media_knihy.findAnotace = values["annotation"]  # Annotation
        # search field is on ly prensent in the simplified mode.
        if "search" in values:
            request_media_knihy.findNazev = values["search"]  # Name
            request_media_knihy.findAutor = values["search"]  # Author
            request_media_knihy.findAnotace = values["search"]  # Annotation
            request_media_knihy.findNakladatelstvi = values[
                "search"
            ]  # Publishing house
            request_media_knihy.orMode = True

        # The result are sorted by date (descending) to present the more recent book
        request_media_knihy.sortByDate = True
        request_media_knihy.sortDescending = True

        error_message = None
        resp = KddApi().factory_create("ns0:resultsetMediaKnihy")
        try:
            resp = KddApi().list_media_books(request_media_knihy)
        except requests.exceptions.ReadTimeout as e:
            if KddApi().is_connected_to_internet():
                error_message = _("Kdd library is unavailable...")
            else:
                error_message = _("no internet...")
            pass
        except Exception as e:
            print(f"{e=}")
            error_message = _("unexpected error ({})".format(str(e)))
            pass

        # Empty previous search result
        self._result = OrderedDict()
        publication_count = 0

        if error_message is not None:
            # Update the result list values
            self._result_listbox.set_list(list(self._result.keys()), 0)
            # Display the error message.
            self._exec_display_error_dialog(error_message=error_message)
            pass
        else:
            if resp is not None and resp.item is not None:
                publication_count = len(resp.item)
            if publication_count > MAX_PUBLICATION_COUNT:
                message = _(
                    "to many result (found {} and maxi is {})".format(
                        publication_count, MAX_PUBLICATION_COUNT
                    )
                )
                self._result[message] = ""
            elif publication_count == 0:
                message = _("no results...")
                self._result[message] = ""
            else:
                # Append result count
                message = _("{} results found...").format(publication_count)
                self._result[message] = ""

                for i in range(publication_count):
                    title = str(resp.item[i].nazev)
                    author = str(resp.item[i].autori)
                    message = " | ".join((title, author))
                    self._result[message] = resp.item[i]
            # Update the result list values
            self._result_listbox.set_list(list(self._result.keys()), 0)
            # Set the focus to the result (easier for user to see that the result change)
            self.set_focus(self._result_listbox)

    def get_annotation(self):
        values = self.get_values()
        current_data = dict()
        if "result" in values and values["result"] in self._result:
            current_data = self._result[values["result"]]
        if "anotace" in current_data:
            return current_data["anotace"]

        return None

    def get_download_info(self):
        id_media = None
        values = self.get_values()
        current_data = dict()
        if "result" in values and values["result"] in self._result:
            current_data = self._result[values["result"]]
        if "id" in current_data:
            id_media = current_data["id"]

        return id_media


class KddMagazineSearchDialogBox(ui.UiDialogBox):
    def __init__(
        self,
        exec_show_annotation,
        exec_download,
        exec_display_error_dialog,
        exec_cancel_kdd_dialog,
    ):
        self._exec_display_error_dialog = exec_display_error_dialog

        self._result = OrderedDict()
        # This ui list box will be updated, once the search button is pressed.
        self._result_listbox = ui.UiListBox(
            name=_("result"), value=("result", list(self._result.keys()))
        )

        self._magazines = self._build_magazines_dict()

        item_list = [
            ui.UiListBox(
                name=_("magazine"), value=("magazine", list(self._magazines.keys()))
            ),
            ui.UiEditBox(name=_("year"), value=("year", "")),
            ui.UiEditBox(name=_("issue number"), value=("issue_number", "")),
            ui.UiButton(
                name=_("&search"), action=self._exec_search, is_auto_close=False
            ),
            self._result_listbox,
            ui.UiButton(
                name=_("&annotation"), action=exec_show_annotation, is_auto_close=False
            ),
            ui.UiButton(name=_("&download"), action=exec_download, is_auto_close=False),
            ui.UiButton(name=_("&close"), action=exec_cancel_kdd_dialog),
        ]
        kwargs = {
            "name": _("Kdd book"),
            "item_list": item_list,
            "action_cancelable": exec_cancel_kdd_dialog,
        }
        super().__init__(**kwargs)

    @staticmethod
    def _build_magazines_dict():
        # Load the magazines dict takes 0.24 secondes (no caching needed)
        result = dict()
        if len(result) == 0:
            try:
                requestFindMaxresOffsetStav = KddApi().factory_create(
                    "ns0:requestFindMaxresOffsetStav"
                )
                result = KddApi().list_magazines(requestFindMaxresOffsetStav)
            except Exception as e:
                pass

        empty_result = KddApi().factory_create("ns0:resultIdNazevAnotace")
        empty_result.nazev = ""
        magazines = OrderedDict([(_("All"), empty_result)])

        for mag in result.item:
            title = mag.nazev
            magazines[title] = mag

        magazines = OrderedDict(sorted(magazines.items(), key=lambda t: t[1].nazev))
        magazines.move_to_end(_("All"), last=False)
        return magazines

    def _exec_search(self):
        values = self.get_values()

        requestMediaCasopisy = KddApi().factory_create("ns0:requestMediaCasopisy")
        requestMediaCasopisy.maxResults = MAX_PUBLICATION_COUNT

        if "magazine" in values:
            requestMediaCasopisy.idCasopis = self._magazines[
                values["magazine"]
            ].id  # magazine id
        if "year" in values:
            requestMediaCasopisy.rok = values["year"]  # Year
        if "issue_number" in values:
            requestMediaCasopisy.poradoveCislo = values["issue_number"]  # issue number

        # The result are sorted by date (descending) to present the more recent magazine
        requestMediaCasopisy.sortByDate = True
        requestMediaCasopisy.sortDescending = True

        error_message = None

        resp = KddApi().factory_create("ns0:resultsetMediaCasopisy")
        try:
            resp = KddApi().list_media_magazines(requestMediaCasopisy)
        except requests.exceptions.ReadTimeout as e:
            if KddApi().is_connected_to_internet():
                error_message = _("Kdd library is unavailable...")
            else:
                error_message = _("no internet...")
            pass
        except Exception as e:
            print(f"{e=}")
            error_message = _("unexpected error ({})".format(str(e)))
            pass

        # Empty previous search result
        self._result = OrderedDict()
        publication_count = 0

        if error_message is not None:
            # Update the result list values
            self._result_listbox.set_list(list(self._result.keys()), 0)
            # Display the error message.
            self._exec_display_error_dialog(error_message=error_message)
            pass
        else:
            if resp is not None and resp.item is not None:
                publication_count = len(resp.item)
            if publication_count > MAX_PUBLICATION_COUNT:
                message = _(
                    "to many result (found {} and maxi is {})".format(
                        publication_count, MAX_PUBLICATION_COUNT
                    )
                )
                self._result[message] = ""
            elif publication_count == 0:
                message = _("no results...")
                self._result[message] = ""
            else:
                # Append result count
                message = _("{} results found...").format(publication_count)
                self._result[message] = ""

                for i in range(publication_count):
                    message = str(resp.item[i].nazev)
                    self._result[message] = resp.item[i]
            # Update the result list values
            self._result_listbox.set_list(list(self._result.keys()), 0)
            # Set the focus to the result (easier for user to see that the result change)
            self.set_focus(self._result_listbox)

    def get_annotation(self):
        values = self.get_values()
        current_data = dict()
        if "result" in values and values["result"] in self._result:
            current_data = self._result[values["result"]]
        if "anotace" in current_data:
            return current_data["anotace"]

        return None

    def get_download_info(self):
        id_media = None
        values = self.get_values()
        current_data = dict()
        if "result" in values and values["result"] in self._result:
            current_data = self._result[values["result"]]
        if "id" in current_data:
            id_media = current_data["id"]

        return id_media

    def get_magazines(self) -> List[Tuple[str, int]]:
        # Call the magazines API
        requestFindMaxresOffsetStav = KddApi().factory_create(
            "ns0:requestFindMaxresOffsetStav"
        )
        result = KddApi().list_magazines(requestFindMaxresOffsetStav)

        magazines_array = []

        if len(result.item):
            for magazine in result.item:
                # FIXME : On pourrait conserver toute la struct pour avoir les info style descriptif du magazine et l'état.
                magazines_array.append((magazine.id, magazine.nazev))

        return magazines_array
