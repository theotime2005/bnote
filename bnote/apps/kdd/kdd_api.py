"""
 bnote project
 Author : Eurobraille
 Date : 2025-04-09
 Licence : Ce fichier est libre de droit. Vous pouvez le modifier et le redistribuer à votre guise.
"""

import ast
from pathlib import Path
from typing import Tuple

import requests
from suds.client import Client
from suds.sudsobject import Object

from bnote.tools.singleton_meta import SingletonMeta

import base64
import xml.etree.ElementTree as ET


class KddApi(metaclass=SingletonMeta):
    URL_API = "http://api.kdd.cz"

    def __init__(
        self, wsdl_url=Path(__file__).resolve().parent / "kdd-api-binding-patched.wsdl"
    ):
        self.client = Client(wsdl_url.as_uri())
        self.__has_valid_credentials = False
        self.__download_in_utf8 = True  # User kdd settings will be changed before download and restored after.

    # Note : Soap header doesn't work well => check_credentials, download will be hardcoded.
    def set_soap_header(self, auth_header):
        self.client.set_options(soapheaders=auth_header)

    def factory_create(self, name):
        """
        Create a WSDL type by name.

        @param name: The name of a type defined in the WSDL.
        @type name: str
        @return: The requested object.
        @rtype: L{Object}

        """
        return self.client.factory.create(name)

    def check_credentials(self, kdd_padding_bytes, user_name, password):
        success, error_success_message = False, ""
        data = "PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz48U09BUC1FTlY6RW52ZWxvcGUgeG1sbnM6U09BUC1FTlY9Imh0dHA6Ly9zY2hlbWFzLnhtbHNvYXAub3JnL3NvYXAvZW52ZWxvcGUvIj48U09BUC1FTlY6SGVhZGVyPjxhdXRoSGVhZGVyPjxhcGlLZXk+e308L2FwaUtleT48dXNlcm5hbWU+e308L3VzZXJuYW1lPjxwYXNzd29yZD57fTwvcGFzc3dvcmQ+PGxhbmc+Y3M8L2xhbmc+PC9hdXRoSGVhZGVyPjwvU09BUC1FTlY6SGVhZGVyPjxTT0FQLUVOVjpCb2R5PjxTT0FQLUVOVjp1c2VyRGV0YWlscy8+PC9TT0FQLUVOVjpCb2R5PjwvU09BUC1FTlY6RW52ZWxvcGU+"
        try:

            response = requests.post(
                KddApi.URL_API,
                data=base64.b64decode(data)
                .decode("utf-8")
                .format(kdd_padding_bytes, user_name, password),
            )
            response.raise_for_status()
            success, error_success_message = True, "OK"
        except requests.exceptions.RequestException as e:
            error_success_message = str(e)
            if response.status_code == 500:
                root = ET.fromstring(response.text)
                try:
                    fault_string_elem = root.find(".//faultstring")
                    fault_string = fault_string_elem.text.strip()
                    error_success_message = fault_string
                except:
                    pass

        return success, error_success_message

    def download(
        self,
        kdd_padding_bytes,
        user_name,
        password,
        folder_path,
        id_media,
        epub_mode=False,
    ) -> (bool, str, str):
        success, file_name, error_message = False, "unknown.zip", ""

        # Setup the konvert_do_utf8 into the kdd user details.
        success_useless, user_details = self.user_details(
            kdd_padding_bytes, user_name, password
        )
        original_user_details_konvert_do_utf8 = user_details.konvert_do_utf8
        user_details.konvert_do_utf8 = self.__download_in_utf8
        self.update_user(kdd_padding_bytes, user_name, password, user_details)

        data = "PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz48U09BUC1FTlY6RW52ZWxvcGUgeG1sbnM6U09BUC1FTlY9Imh0dHA6Ly9zY2hlbWFzLnhtbHNvYXAub3JnL3NvYXAvZW52ZWxvcGUvIj48U09BUC1FTlY6SGVhZGVyPjxhdXRoSGVhZGVyPjxhcGlLZXk+e308L2FwaUtleT48dXNlcm5hbWU+e308L3VzZXJuYW1lPjxwYXNzd29yZD57fTwvcGFzc3dvcmQ+PGxhbmc+Y3M8L2xhbmc+PC9hdXRoSGVhZGVyPjwvU09BUC1FTlY6SGVhZGVyPjxTT0FQLUVOVjpCb2R5PjxTT0FQLUVOVjptZWRpYURvd25sb2FkPjxwYXJhbWV0ZXJzPjxpZE1lZGlhPnt9PC9pZE1lZGlhPjwvcGFyYW1ldGVycz48L1NPQVAtRU5WOm1lZGlhRG93bmxvYWQ+PC9TT0FQLUVOVjpCb2R5PjwvU09BUC1FTlY6RW52ZWxvcGU+"
        try:
            response = requests.post(
                KddApi.URL_API,
                data=base64.b64decode(data)
                .decode("utf-8")
                .format(kdd_padding_bytes, user_name, password, id_media),
            )
            response.raise_for_status()

            # Parser directement la chaîne de caractères XML
            root = ET.fromstring(response.text)

            try:
                file_name_elem = root.find(".//file_name")
                file_name = file_name_elem.text.strip()
            except:
                # Continue with "unknown.zip" filename
                pass

            # if (folder_path / Path(file_name)).exists():
            #     # Gérer le cas où le fichier existe déjà ?
            #     return False, "Le fichier existe déjà"

            # Rechercher la balise 'file_body'
            file_content_elem = root.find(".//file_body")

            if file_content_elem is not None:
                # Extraire et décoder la base64
                encoded_data = file_content_elem.text.strip()
                zip_binary = base64.b64decode(encoded_data)

                # Écrire le fichier ZIP
                with open(folder_path / Path(file_name), "wb") as zip_file:
                    zip_file.write(zip_binary)
                    success = True
            else:
                error_message = "<file_body> tag was not found."
        except requests.exceptions.RequestException as e:
            error_message = str(e)
            if response.status_code == 500:
                root = ET.fromstring(response.text)
                try:
                    fault_string_elem = root.find(".//faultstring")
                    fault_string = fault_string_elem.text.strip()
                    error_message = fault_string
                except:
                    pass

        except Exception as e:
            error_message = str(e)

        # Restore the konvert_do_utf8 into the kdd user details.
        user_details.konvert_do_utf8 = original_user_details_konvert_do_utf8
        self.update_user(kdd_padding_bytes, user_name, password, user_details)

        return success, file_name, error_message

    # -------------------------------------------------------------------------------------------
    # Knihy (books) PARTIE PRIORITAIRE
    # -------------------------------------------------------------------------------------------

    def list_media_books(self, requestMediaKnihy):
        return self.client.service.listMediaKnihy(requestMediaKnihy)

    def count_media_books(self, requestCountMediaKnihy):
        return self.client.service.countMediaKnihy(requestCountMediaKnihy)

    def list_book_types(self):
        return self.client.service.listKnihyTypy()

    def list_book_genres(self, requestIdTypFind):
        return self.client.service.listKnihyZanry(requestIdTypFind)

    def list_book_formats(self, requestIdTypFind):
        return self.client.service.listKnihyFormy(requestIdTypFind)

    def list_authors(self, requestFindMaxresOffset):
        return self.client.service.listAutory(requestFindMaxresOffset)

    def list_publishers(self, requestFindMaxresOffset):
        return self.client.service.listNakladatelstvi(requestFindMaxresOffset)

    def list_comment_ratings(self, requestKomentare):
        return self.client.service.listKomentare(requestKomentare)

    def get_padding_bytes(self):
        data = "WzU3LCA3MiwgODksIDgxLCA3MCwgNjksIDExNywgNzEsIDExNSwgNjksIDU2LCA4NSwgOTgsIDc1LCA3MywgMTIwLCA5OSwgMTE5LCA2NSwgMTE2LCA5MCwgMTEyLCA1NCwgNzQsIDExMSwgMTA0LCAxMjIsIDExOSwgNTMsIDU3LCA3MSwgNTYsIDEwMCwgOTksIDgyLCA3OSwgNDksIDEyMiwgODYsIDEwMSwgMTIwLCAxMTUsIDExOCwgNzQsIDExNCwgMTAzLCA3OSwgNjcsIDUzLCA3OSwgNTcsIDExNywgMTA4LCA2NiwgODQsIDExNywgODIsIDY4LCA0OCwgMTAxLCAxMDUsIDExNSwgMTAyLCAxMTksIDY1LCA1NiwgNTYsIDU1LCA5NywgNzEsIDk4LCA1NSwgNzksIDQ5LCAxMDEsIDU1LCA3MSwgMTA3LCA3OSwgMTAxLCA3MSwgODYsIDExMiwgNjYsIDQ4LCAxMDcsIDgyLCAxMTAsIDY4LCAxMTIsIDQ4LCAxMDEsIDg0LCA1MiwgODAsIDUzLCA3NiwgNzEsIDEwMywgMTAwLCA4OSwgODgsIDExMywgNTYsIDg1LCAxMjEsIDcwLCAxMDQsIDgzLCA1NiwgNzcsIDgzLCA5NywgOTgsIDg4LCA5NywgNzAsIDcyLCA0OCwgODRd"
        return (
            ast.literal_eval(base64.b64decode(data).decode("utf-8")),
            len(data) == 693,
            64 % 8,
        )

    # -------------------------------------------------------------------------------------------
    # Casopisy (magazines)  PARTIE PRIORITAIRE
    # -------------------------------------------------------------------------------------------

    def list_media_magazines(self, requestMediaCasopisy):
        return self.client.service.listMediaCasopisy(requestMediaCasopisy)

    def count_media_magazines(self, requestCountMediaCasopisy):
        return self.client.service.countMediaCasopisy(requestCountMediaCasopisy)

    def list_magazines(self, requestFindMaxresOffsetStav):
        return self.client.service.listCasopisy(requestFindMaxresOffsetStav)

    # -------------------------------------------------------------------------------------------
    # Zvukové dokumenty (Audio documents) PHASE 2
    # -------------------------------------------------------------------------------------------

    def list_audio_types(self):
        return self.client.service.listAudioTypy()

    def list_audio_genres(self, requestIdTypFind):
        return self.client.service.listAudioZanry(requestIdTypFind)

    def list_audio_tv_serials(self, requestFindMaxresOffset):
        return self.client.service.listAudioSerie(requestFindMaxresOffset)

    def list_directors(self, requestFindMaxresOffset):
        return self.client.service.listRezie(requestFindMaxresOffset)

    def list_audio_documents(self, requestMediaAudio):
        return self.client.service.listMediaAudio(requestMediaAudio)

    def count_audio_documents(self, requestCountMediaAudio):
        return self.client.service.countMediaAudio(requestCountMediaAudio)

    # -------------------------------------------------------------------------------------------
    # Zora (audio magazines) PHASE 2
    # -------------------------------------------------------------------------------------------
    def list_audio_magazines_zora(self, requestFindMaxresOffsetStav):
        return self.client.service.listCasopisyZora(requestFindMaxresOffsetStav)

    def list_audio_magazines_years_zora(self, requestIdCasopis):
        return self.client.service.listRokyZora(requestIdCasopis)

    def list_media_zora(self, requestMediaZora):
        return self.client.service.listMediaZora(requestMediaZora)

    def count_media_zora(self, requestCountMediaZora):
        return self.client.service.countMediaZora(requestCountMediaZora)

    def fetch_text_article_zora(self, requestIdClanek):
        return self.client.service.zoraClanekText(requestIdClanek)

    def download_zora(self, requestZoraDownload):
        return self.client.service.zoraDownload(requestZoraDownload)

    # -------------------------------------------------------------------------------------------
    # Media (not applicable to Zora files)
    # -------------------------------------------------------------------------------------------
    def media_description(self, requestIdMedia):
        return self.client.service.mediaDescription(requestIdMedia)

    def media_download(self, requestMediaDownload):
        return self.client.service.mediaDownload(requestMediaDownload)

    # -------------------------------------------------------------------------------------------
    # Users
    # -------------------------------------------------------------------------------------------
    def register_user(self, requestRegisterUser):
        return self.client.service.registerUser(requestRegisterUser)

    # def user_details(self):
    #     return self.client.service.userDetails()

    def user_details(
        self, kdd_padding_bytes, user_name, password
    ) -> Tuple[bool, Object]:
        success, user = False, self.factory_create("ns0:requestUpdateUser")
        data = "PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz48U09BUC1FTlY6RW52ZWxvcGUgeG1sbnM6U09BUC1FTlY9Imh0dHA6Ly9zY2hlbWFzLnhtbHNvYXAub3JnL3NvYXAvZW52ZWxvcGUvIj48U09BUC1FTlY6SGVhZGVyPjxhdXRoSGVhZGVyPjxhcGlLZXk+e308L2FwaUtleT48dXNlcm5hbWU+e308L3VzZXJuYW1lPjxwYXNzd29yZD57fTwvcGFzc3dvcmQ+PGxhbmc+Y3M8L2xhbmc+PC9hdXRoSGVhZGVyPjwvU09BUC1FTlY6SGVhZGVyPjxTT0FQLUVOVjpCb2R5PjxTT0FQLUVOVjp1c2VyRGV0YWlscy8+PC9TT0FQLUVOVjpCb2R5PjwvU09BUC1FTlY6RW52ZWxvcGU+"
        try:
            response = requests.post(
                KddApi.URL_API,
                data=base64.b64decode(data)
                .decode("utf-8")
                .format(kdd_padding_bytes, user_name, password),
            )
            response.raise_for_status()
            root = ET.fromstring(response.text)
            try:
                element = root.find(".//konvert_do_utf8")
                if element is not None and element.text is not None:
                    if element.text.strip() == "true":
                        user.konvert_do_utf8 = True
                    elif element.text.strip() == "false":
                        user.konvert_do_utf8 = False
                element = root.find(".//email")
                if element is not None and element.text is not None:
                    user.email = element.text.strip()
                else:
                    user.mail = ""
                element = root.find(".//name")
                if element is not None and element.text is not None:
                    user.name = element.text.strip()
                else:
                    user.name = ""
                element = root.find(".//surname")
                if element is not None and element.text is not None:
                    user.surname = element.text.strip()
                else:
                    user.surname = ""
                element = root.find(".//street")
                if element is not None and element.text is not None:
                    user.street = element.text.strip()
                else:
                    user.street = ""
                element = root.find(".//city")
                if element is not None and element.text is not None:
                    user.city = element.text.strip()
                else:
                    user.city = ""
                element = root.find(".//zip")
                if element is not None and element.text is not None:
                    user.zip = element.text.strip()
                else:
                    user.zip = ""
                element = root.find(".//sex")
                if element is not None and element.text is not None:
                    user.sex = element.text.strip()
                element = root.find(".//phone")
                if element is not None and element.text is not None:
                    user.phone = element.text.strip()
                element = root.find(".//blind")
                if element is not None and element.text is not None:
                    if element.text.strip() == "true":
                        user.blind = True
                    elif element.text.strip() == "false":
                        user.blind = False
                element = root.find(".//braillsky_radek")
                if element is not None and element.text is not None:
                    if element.text.strip() == "true":
                        user.braillsky_radek = True
                    elif element.text.strip() == "false":
                        user.konvert_do_utf8 = False
                element = root.find(".//pc_v_praci")
                if element is not None and element.text is not None:
                    if element.text.strip() == "true":
                        user.pc_v_praci = True
                    elif element.text.strip() == "false":
                        user.pc_v_praci = False
            except Exception as e:
                # print("Error: Could not find user details")
                # print(f"{e=}")
                pass

            success = True
        except requests.exceptions.RequestException as e:
            pass

        return success, user

    def user_credit(self):
        return self.client.service.userCredit()

    # def update_user(self, requestUpdateUser):
    #     return self.client.service.updateUser(requestUpdateUser)
    def update_user(self, kdd_padding_bytes, user_name, password, requestUpdateUser):
        data = "PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz48U09BUC1FTlY6RW52ZWxvcGUgeG1sbnM6U09BUC1FTlY9Imh0dHA6Ly9zY2hlbWFzLnhtbHNvYXAub3JnL3NvYXAvZW52ZWxvcGUvIj48U09BUC1FTlY6SGVhZGVyPjxhdXRoSGVhZGVyPjxhcGlLZXk+e308L2FwaUtleT48dXNlcm5hbWU+e308L3VzZXJuYW1lPjxwYXNzd29yZD57fTwvcGFzc3dvcmQ+PGxhbmc+Y3M8L2xhbmc+PC9hdXRoSGVhZGVyPjwvU09BUC1FTlY6SGVhZGVyPjxTT0FQLUVOVjpCb2R5PjxTT0FQLUVOVjp1cGRhdGVVc2VyPjxwYXJhbWV0ZXJzPjxlbWFpbD57fTwvZW1haWw+PG5hbWU+e308L25hbWU+PHN1cm5hbWU+e308L3N1cm5hbWU+PHN0cmVldD57fTwvc3RyZWV0PjxjaXR5Pnt9PC9jaXR5Pjx6aXA+e308L3ppcD48c2V4Pnt9PC9zZXg+PHBob25lPnt9PC9waG9uZT48YmxpbmQ+e308L2JsaW5kPjxicmFpbGxza3lfcmFkZWs+e308L2JyYWlsbHNreV9yYWRlaz48cGNfdl9wcmFjaT57fTwvcGNfdl9wcmFjaT48a29udmVydF9kb191dGY4Pnt9PC9rb252ZXJ0X2RvX3V0Zjg+PC9wYXJhbWV0ZXJzPjwvU09BUC1FTlY6dXBkYXRlVXNlcj48L1NPQVAtRU5WOkJvZHk+PC9TT0FQLUVOVjpFbnZlbG9wZT4="
        try:
            response = requests.post(
                KddApi.URL_API,
                data=base64.b64decode(data)
                .decode("utf-8")
                .format(
                    kdd_padding_bytes,
                    user_name,
                    password,
                    requestUpdateUser.email,
                    requestUpdateUser.name,
                    requestUpdateUser.surname,
                    requestUpdateUser.street,
                    requestUpdateUser.city,
                    requestUpdateUser.zip,
                    requestUpdateUser.sex,
                    requestUpdateUser.phone,
                    requestUpdateUser.blind,
                    requestUpdateUser.braillsky_radek,
                    requestUpdateUser.pc_v_praci,
                    requestUpdateUser.konvert_do_utf8,
                ),
            )
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            # print(f"{e.strerror=}")
            pass
        except Exception as e:
            # print(f"{str(e)=}")
            pass

    def update_password(self, requestUpdatePassword):
        return self.client.service.updatePassword(requestUpdatePassword)

    def fetch_user_comment_rating(self, requestMyHodnoceni):
        return self.client.service.myHodnoceni(requestMyHodnoceni)

    def send_user_comment_rating(self, requestSendHodnoceni):
        return self.client.service.sendHodnoceni(requestSendHodnoceni)

    # Functions that require username + password in the header section of the request
    # • mediaDownload
    # • updateUser
    # • userDetails
    # • updatePassword
    # • myHodnoceni
    # • sendHodnoceni

    # The following functions do not require username+password, but will return null 'cena' (price) without login:
    # • listMediaKnihy
    # • listMediaCasopisy
    # • listMediaAudio
    # • mediaDescription

    # The following functions do not require username+password, but will return only older Zora info if the current year
    # has not been purchased by the client:
    # • listMediaZora
    # • countMediaZora
    # • zoraClanekText
    # • zoraDownload

    # Send a request to google to check if Internet is available or not
    @staticmethod
    def is_connected_to_internet():
        try:
            requests.get("https://www.google.com", timeout=0.5)
            return True
        except Exception as e:
            # print(f"{e=}")
            return False

    # Dictionary Czech - English
    # Jmeno = name
    # stav = state
    # typ = type
    # Zanr = genre
    # forma = forme
    # Autor = Author
    # Nakladatelstvi = Publishing house
    # nazev = name
    # Podnazev = Subtitle
    # PrekladNazvu = TranslationName
    # Anotace = annotation

    # rok_vydani = release_year
    # typ_dokumentu = document type

    # MediaKnihy = MediaBooks
    # Casopis = Magazine

    # rok = year
    # poradoveCislo = issue number

    # udaje = data
    # cena = price
    # poradove_cislo = serial number

    # komentar = comment
    # precteno = well done
    # hodnoceni = evaluated
    # verejny = public
    # poradoveCislo = serial number

    # findClanekObsah = findArticleTable of Contents
    # clanky_vyhledane = articles_searched


if __name__ == "__main__":
    if KddApi().is_connected_to_internet():
        print("Vous êtes connecté à Internet.")
    else:
        print("Vous n'êtes pas connecté à Internet.")
